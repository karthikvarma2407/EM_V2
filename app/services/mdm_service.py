import json
import time
import logging
from typing import Dict, Any, Optional
from openai import OpenAI
from app.core.config import settings
from app.schemas.schemas import LLMResponse, MDMElement
from app.utils.text_preprocessing import preprocess_medical_text

logger = logging.getLogger(__name__)


class MDMService:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = settings.openai_model
        self.prompt_template = self._load_mdm_prompt_template()
    
    def _load_mdm_prompt_template(self) -> str:
        """Load the MDM prompt template from database or use default"""
        # TODO: Load from database, for now use default
        return """You are a medical coding expert. Your task is to determine the MDM (Medical Decision Making) level for a patient encounter based on AMA 2023 guidelines.

### Patient Encounter Data
- Progress Notes: {progress_notes}
- Past Medical History: {pmh}
- Assessment & Plan: {a_and_p}
- Current Visit Labs: {current_visit_labs}
- Current Visit Medications: {current_visit_meds}
- Outpatient Medications: {outpatient_meds}
- Non-radiology Tests: {non_rad}

### Instructions
1. Evaluate the MDM according to **AMA guidelines (2023)** using the 3 elements:
   - **Problems** (Number and complexity of problems addressed)
   - **Data** (Amount and complexity of data reviewed and analyzed)
   - **Risk** (Risk of complications and morbidity/mortality of management)

2. For each element:
   - Assign level: Minimal, Low, Moderate, High.
   - Justify with **direct citations** from AMA guidelines.
   - Point to exact patient record evidence that supports your reasoning.

3. Derive the **Final MDM Level** according to AMA rules:
   - Final MDM is the highest level reached by 2 of 3 elements.

### Output JSON Schema
{{
  "guarantor_id": "{guarantor_id}",
  "dos": "{dos}",
  "problems": {{
    "level": "Moderate",
    "justification": "...",
    "guideline_reference": "AMA MDM Table 1, 2023"
  }},
  "data": {{
    "level": "Low",
    "justification": "...",
    "guideline_reference": "AMA MDM Table 2, 2023"
  }},
  "risk": {{
    "level": "Moderate",
    "justification": "...",
    "guideline_reference": "AMA MDM Table 3, 2023"
  }},
  "final_mdm": {{
    "level": "Moderate",
    "justification": "2 of 3 elements are Moderate",
    "guideline_reference": "AMA 2023 MDM Scoring Rules"
  }}
}}"""

    def predict_mdm_level(self, patient_data: Dict[str, Any]) -> Optional[LLMResponse]:
        """
        Predict MDM level for a patient encounter using GPT-5
        
        Args:
            patient_data: Dictionary containing patient encounter information
            
        Returns:
            LLMResponse object with MDM prediction or None if failed
        """
        try:
            start_time = time.time()
            
            # Preprocess medical text
            processed_data = self._preprocess_patient_data(patient_data)
            
            # Create prompt with patient data
            prompt = self._create_prompt(processed_data)
            
            # Call OpenAI API
            response = self._call_openai_api(prompt)
            
            if not response:
                return None
            
            # Parse and validate response
            mdm_prediction = self._parse_llm_response(response)
            
            if not mdm_prediction:
                return None
            
            # Calculate processing time
            processing_time = time.time() - start_time
            
            # Add processing time to response
            mdm_prediction.processing_time = processing_time
            
            return mdm_prediction
            
        except Exception as e:
            logger.error(f"Error predicting MDM level: {str(e)}")
            return None
    
    def _preprocess_patient_data(self, patient_data: Dict[str, Any]) -> Dict[str, Any]:
        """Preprocess patient data for LLM input"""
        processed = {}
        
        # Clean and normalize text fields
        text_fields = [
            'progress_notes', 'past_medical_history', 'assessment_and_plan',
            'recent_labs', 'current_visit_labs', 'current_visit_medications',
            'outpatient_medications', 'non_rad'
        ]
        
        for field in text_fields:
            if field in patient_data and patient_data[field]:
                processed[field] = preprocess_medical_text(patient_data[field])
            else:
                processed[field] = "Not provided"
        
        # Add other fields
        processed['guarantor_id'] = patient_data.get('guarantor_id', 'Unknown')
        processed['dos'] = patient_data.get('dos', 'Unknown date')
        
        return processed
    
    def _create_prompt(self, patient_data: Dict[str, Any]) -> str:
        """Create the prompt with patient data"""
        return self.prompt_template.format(
            guarantor_id=patient_data['guarantor_id'],
            dos=patient_data['dos'],
            progress_notes=patient_data['progress_notes'],
            pmh=patient_data['past_medical_history'],
            a_and_p=patient_data['assessment_and_plan'],
            current_visit_labs=patient_data['current_visit_labs'],
            current_visit_meds=patient_data['current_visit_medications'],
            outpatient_meds=patient_data['outpatient_medications'],
            non_rad=patient_data['non_rad']
        )
    
    def _call_openai_api(self, prompt: str) -> Optional[str]:
        """Call OpenAI API with the prompt"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a medical coding expert specializing in MDM level determination."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,  # Low temperature for consistent medical coding
                max_tokens=2000,
                response_format={"type": "json_object"}
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            return None
    
    def _parse_llm_response(self, response_text: str) -> Optional[LLMResponse]:
        """Parse and validate LLM response"""
        try:
            # Parse JSON response
            response_data = json.loads(response_text)
            
            # Validate required fields
            required_fields = ['guarantor_id', 'dos', 'problems', 'data', 'risk', 'final_mdm']
            for field in required_fields:
                if field not in response_data:
                    logger.error(f"Missing required field: {field}")
                    return None
            
            # Create MDM elements
            problems = MDMElement(**response_data['problems'])
            data = MDMElement(**response_data['data'])
            risk = MDMElement(**response_data['risk'])
            final_mdm = MDMElement(**response_data['final_mdm'])
            
            # Create and return LLM response
            return LLMResponse(
                guarantor_id=response_data['guarantor_id'],
                dos=response_data['dos'],
                problems=problems,
                data=data,
                risk=risk,
                final_mdm=final_mdm
            )
            
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Response validation error: {str(e)}")
            return None
    
    def update_prompt_template(self, new_template: str, version: str):
        """Update the prompt template with new version"""
        # TODO: Save to database
        self.prompt_template = new_template
        logger.info(f"Updated prompt template to version: {version}")
    
    def get_confidence_score(self, mdm_prediction: LLMResponse) -> float:
        """Calculate confidence score based on prediction consistency"""
        # Simple confidence scoring - can be enhanced
        levels = [mdm_prediction.problems.level, mdm_prediction.data.level, mdm_prediction.risk.level]
        
        # Count unique levels
        unique_levels = len(set(levels))
        
        # Higher confidence if levels are more consistent
        if unique_levels == 1:
            return 0.95  # All elements same level
        elif unique_levels == 2:
            return 0.85  # Two levels
        else:
            return 0.70  # Three different levels
