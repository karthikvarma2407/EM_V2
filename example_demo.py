#!/usr/bin/env python3
"""
MDM Level Prediction System - Live Demo
Demonstrates the complete workflow with realistic medical scenarios
"""

import sys
import json
import pandas as pd
from datetime import datetime, date
from pathlib import Path

# Add the app directory to Python path
sys.path.append(str(Path(__file__).parent))

from app.services.mdm_service import MDMService
from app.utils.text_preprocessing import preprocess_medical_text, extract_lab_values, extract_medications
from app.schemas.schemas import PatientCreate, MDMElement

def create_sample_patients():
    """Create realistic sample patient data"""
    patients = [
        {
            "guarantor_id": "P001",
            "dos": "2024-01-15",
            "progress_notes": """
            67-year-old male presents to ED with acute onset chest pain and shortness of breath. 
            Pain started 2 hours ago, described as crushing, substernal, radiating to left arm. 
            Associated with diaphoresis and nausea. Patient has history of hypertension, diabetes mellitus type 2, 
            and hyperlipidemia. Takes metformin, lisinopril, and atorvastatin.
            
            Physical exam: BP 160/95, HR 110, RR 24, O2 sat 92% on room air. 
            Patient appears diaphoretic and in moderate distress. 
            Cardiac exam reveals regular rhythm, no murmurs. Lungs clear bilaterally.
            """,
            "past_medical_history": "Hypertension, Diabetes mellitus type 2, Hyperlipidemia, Former smoker (quit 5 years ago)",
            "assessment_and_plan": """
            Acute coronary syndrome, rule out myocardial infarction.
            - Obtain 12-lead EKG - shows ST elevation in leads II, III, aVF
            - Cardiac enzymes - Troponin I elevated at 2.5 ng/mL (normal <0.04)
            - Chest X-ray - no acute findings
            - Admit to cardiac unit for monitoring
            - Start dual antiplatelet therapy (aspirin 325mg, clopidogrel 600mg loading dose)
            - Initiate heparin protocol
            - Cardiology consultation for urgent cardiac catheterization
            - NPO for procedure
            """,
            "current_visit_labs": "Troponin I: 2.5 ng/mL, CK-MB: 45 ng/mL, BNP: 180 pg/mL, Glucose: 180 mg/dL, Creatinine: 1.2 mg/dL",
            "current_visit_medications": "Aspirin 325mg, Clopidogrel 600mg, Heparin per protocol, Metoprolol 25mg BID",
            "outpatient_medications": "Metformin 1000mg BID, Lisinopril 10mg daily, Atorvastatin 40mg daily",
            "non_rad": "12-lead EKG, Cardiac enzymes, BNP"
        },
        {
            "guarantor_id": "P002", 
            "dos": "2024-01-14",
            "progress_notes": """
            45-year-old female returns for diabetes follow-up. Patient reports good adherence to medications 
            and dietary modifications. Checking blood glucose 2-3 times daily with readings ranging 120-160 mg/dL. 
            No episodes of hypoglycemia. Some mild fatigue but otherwise feeling well.
            
            Physical exam: BP 135/82, HR 78, BMI 28.5. 
            HEENT normal, cardiac regular rate and rhythm, lungs clear, 
            extremities show no edema, feet exam normal with intact sensation.
            """,
            "past_medical_history": "Diabetes mellitus type 2 (diagnosed 3 years ago), Hypertension, Obesity",
            "assessment_and_plan": """
            Type 2 diabetes mellitus, stable but suboptimal control.
            - HbA1c today 7.2% (goal <7%)
            - Continue metformin 1000mg BID
            - Increase glipizide from 5mg to 10mg daily
            - Reinforce dietary counseling and exercise
            - Continue lisinopril for BP control
            - Follow up in 3 months
            - Annual eye exam scheduled
            """,
            "current_visit_labs": "HbA1c: 7.2%, Fasting glucose: 145 mg/dL, Creatinine: 0.9 mg/dL, Microalbumin: normal",
            "current_visit_medications": "Metformin 1000mg BID, Glipizide increased to 10mg daily",
            "outpatient_medications": "Metformin 1000mg BID, Glipizide 5mg daily, Lisinopril 5mg daily",
            "non_rad": "Point-of-care HbA1c, Basic metabolic panel"
        },
        {
            "guarantor_id": "P003",
            "dos": "2024-01-13", 
            "progress_notes": """
            28-year-old healthy female presents for annual physical examination. 
            No current complaints. Exercises regularly, non-smoker, social alcohol use. 
            Family history significant for breast cancer in mother at age 55.
            
            Physical exam: BP 118/72, HR 68, BMI 22.1. 
            General appearance well, HEENT normal, cardiac regular rate and rhythm, 
            lungs clear, abdomen soft, extremities normal.
            """,
            "past_medical_history": "No significant past medical history. Up to date on vaccinations.",
            "assessment_and_plan": """
            Healthy young adult, routine preventive care.
            - Continue current lifestyle habits
            - Pap smear due (last done 2 years ago) - scheduled
            - Mammogram not yet indicated given age
            - Discussed breast self-examination
            - Return for routine care in 1 year
            - Contact with any concerns
            """,
            "current_visit_labs": "None obtained",
            "current_visit_medications": "None",
            "outpatient_medications": "Multivitamin daily",
            "non_rad": "None"
        }
    ]
    
    return patients

def demonstrate_text_preprocessing(patient_data):
    """Demonstrate text preprocessing capabilities"""
    print("🧪 TEXT PREPROCESSING DEMONSTRATION")
    print("=" * 60)
    
    # Original text
    original_notes = patient_data["progress_notes"]
    print(f"📝 Original Progress Notes ({len(original_notes)} chars):")
    print(f"   {original_notes[:200]}...")
    print()
    
    # Preprocessed text
    processed_notes = preprocess_medical_text(original_notes)
    print(f"🔧 Preprocessed Text ({len(processed_notes)} chars):")
    print(f"   {processed_notes[:200]}...")
    print()
    
    # Extract lab values
    lab_text = patient_data.get("current_visit_labs", "")
    if lab_text:
        lab_values = extract_lab_values(lab_text)
        print(f"🔬 Extracted Lab Values:")
        for lab, value in lab_values.items():
            print(f"   - {lab}: {value}")
        print()
    
    # Extract medications
    med_text = patient_data.get("current_visit_medications", "")
    if med_text:
        medications = extract_medications(med_text)
        print(f"💊 Extracted Medications:")
        for med in medications:
            print(f"   - {med}")
        print()

def demonstrate_mdm_prediction(patient_data):
    """Demonstrate MDM prediction (simulated since we don't have OpenAI key)"""
    print("🤖 MDM PREDICTION DEMONSTRATION")
    print("=" * 60)
    
    print(f"👤 Patient: {patient_data['guarantor_id']}")
    print(f"📅 Date of Service: {patient_data['dos']}")
    print()
    
    # Simulate the preprocessing and prompt creation without initializing OpenAI client
    from app.utils.text_preprocessing import preprocess_medical_text
    
    # Preprocess data manually for demo
    processed_data = {}
    text_fields = [
        'progress_notes', 'past_medical_history', 'assessment_and_plan',
        'recent_labs', 'current_visit_labs', 'current_visit_medications',
        'outpatient_medications', 'non_rad'
    ]
    
    for field in text_fields:
        if field in patient_data and patient_data[field]:
            processed_data[field] = preprocess_medical_text(patient_data[field])
        else:
            processed_data[field] = "Not provided"
    
    processed_data['guarantor_id'] = patient_data.get('guarantor_id', 'Unknown')
    processed_data['dos'] = patient_data.get('dos', 'Unknown date')
    
    # Create simulated prompt
    prompt_template = """You are a medical coding expert. Your task is to determine the MDM (Medical Decision Making) level for a patient encounter based on AMA 2023 guidelines.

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
   - Final MDM is the highest level reached by 2 of 3 elements."""
   
    prompt = prompt_template.format(
        guarantor_id=processed_data['guarantor_id'],
        dos=processed_data['dos'],
        progress_notes=processed_data['progress_notes'],
        pmh=processed_data['past_medical_history'],
        a_and_p=processed_data['assessment_and_plan'],
        current_visit_labs=processed_data['current_visit_labs'],
        current_visit_meds=processed_data['current_visit_medications'],
        outpatient_meds=processed_data['outpatient_medications'],
        non_rad=processed_data['non_rad']
    )
    
    print("📋 Generated Prompt for GPT-5:")
    print("-" * 40)
    print(prompt[:800] + "..." if len(prompt) > 800 else prompt)
    print("-" * 40)
    print()
    
    # Simulate MDM prediction based on patient complexity
    if "acute coronary syndrome" in patient_data["assessment_and_plan"].lower():
        # High complexity case
        simulated_prediction = {
            "guarantor_id": patient_data["guarantor_id"],
            "dos": patient_data["dos"],
            "problems": {
                "level": "High",
                "justification": "Multiple chronic conditions (hypertension, diabetes) with acute life-threatening presentation (ACS/MI). Extensive evaluation and management required.",
                "guideline_reference": "AMA MDM Table 1, 2023 - High complexity problems"
            },
            "data": {
                "level": "High", 
                "justification": "Extensive data reviewed: EKG with ST changes, elevated cardiac enzymes, multiple lab values, imaging studies. Complex interpretation required.",
                "guideline_reference": "AMA MDM Table 2, 2023 - High complexity data"
            },
            "risk": {
                "level": "High",
                "justification": "High risk of morbidity/mortality from acute MI. Emergency interventions required including cardiac catheterization.",
                "guideline_reference": "AMA MDM Table 3, 2023 - High risk management"
            },
            "final_mdm": {
                "level": "High",
                "justification": "All three elements (Problems, Data, Risk) are at High level",
                "guideline_reference": "AMA 2023 MDM Scoring Rules"
            }
        }
    elif "diabetes" in patient_data["assessment_and_plan"].lower() and "follow-up" in patient_data["progress_notes"].lower():
        # Moderate complexity case
        simulated_prediction = {
            "guarantor_id": patient_data["guarantor_id"],
            "dos": patient_data["dos"],
            "problems": {
                "level": "Moderate",
                "justification": "Chronic illness (diabetes) with mild exacerbation requiring medication adjustment.",
                "guideline_reference": "AMA MDM Table 1, 2023 - Moderate complexity problems"
            },
            "data": {
                "level": "Low",
                "justification": "Limited data reviewed: HbA1c, basic labs, routine monitoring.",
                "guideline_reference": "AMA MDM Table 2, 2023 - Low complexity data"
            },
            "risk": {
                "level": "Moderate", 
                "justification": "Moderate risk from diabetes complications, medication adjustment required.",
                "guideline_reference": "AMA MDM Table 3, 2023 - Moderate risk management"
            },
            "final_mdm": {
                "level": "Moderate",
                "justification": "Two of three elements (Problems, Risk) are at Moderate level",
                "guideline_reference": "AMA 2023 MDM Scoring Rules"
            }
        }
    else:
        # Low complexity case
        simulated_prediction = {
            "guarantor_id": patient_data["guarantor_id"],
            "dos": patient_data["dos"],
            "problems": {
                "level": "Minimal",
                "justification": "Routine preventive care visit, no acute issues identified.",
                "guideline_reference": "AMA MDM Table 1, 2023 - Minimal complexity problems"
            },
            "data": {
                "level": "Minimal",
                "justification": "Minimal data reviewed, routine physical examination only.",
                "guideline_reference": "AMA MDM Table 2, 2023 - Minimal complexity data"
            },
            "risk": {
                "level": "Minimal",
                "justification": "Minimal risk, routine preventive care with no interventions.",
                "guideline_reference": "AMA MDM Table 3, 2023 - Minimal risk management"
            },
            "final_mdm": {
                "level": "Minimal",
                "justification": "All three elements are at Minimal level",
                "guideline_reference": "AMA 2023 MDM Scoring Rules"
            }
        }
    
    return simulated_prediction

def display_mdm_results(prediction):
    """Display MDM prediction results in a formatted way"""
    print("🎯 MDM PREDICTION RESULTS")
    print("=" * 60)
    
    def get_level_emoji(level):
        emoji_map = {
            "Minimal": "🟢",
            "Low": "🔵", 
            "Moderate": "🟡",
            "High": "🔴"
        }
        return emoji_map.get(level, "⚪")
    
    # Display each element
    elements = ["problems", "data", "risk", "final_mdm"]
    element_names = ["Problems", "Data", "Risk", "Final MDM"]
    
    for element, name in zip(elements, element_names):
        element_data = prediction[element]
        emoji = get_level_emoji(element_data["level"])
        
        print(f"{emoji} {name}: {element_data['level']}")
        print(f"   Justification: {element_data['justification']}")
        print(f"   Reference: {element_data['guideline_reference']}")
        print()

def create_sample_excel_file():
    """Create a sample Excel file for testing upload functionality"""
    patients = create_sample_patients()
    
    # Convert to DataFrame
    df = pd.DataFrame(patients)
    
    # Save to Excel
    excel_path = "sample_patients.xlsx"
    df.to_excel(excel_path, index=False)
    
    print(f"📊 Created sample Excel file: {excel_path}")
    print(f"   Contains {len(patients)} patient records")
    print(f"   Columns: {', '.join(df.columns)}")
    
    return excel_path

def demonstrate_validation_workflow(prediction):
    """Demonstrate the human validation workflow"""
    print("👨‍⚕️ HUMAN VALIDATION DEMONSTRATION")
    print("=" * 60)
    
    print("Medical coder reviews the AI prediction:")
    print()
    
    # Simulate human feedback
    feedback_scenarios = [
        {
            "validator": "Dr. Sarah Johnson, MD",
            "corrections": {
                "problems_level": "High",  # AI said High, human agrees
                "data_level": "High",      # AI said High, human agrees  
                "risk_level": "High",      # AI said High, human agrees
                "final_level": "High"      # AI said High, human agrees
            },
            "comment": "Agree with AI assessment. Clear high-complexity case with acute MI requiring emergent intervention.",
            "accuracy": "Correct"
        },
        {
            "validator": "Dr. Michael Chen, MD",
            "corrections": {
                "problems_level": "High",     # AI said Moderate, human corrects to High
                "data_level": "Moderate",     # AI said Low, human corrects to Moderate
                "risk_level": "Moderate",     # AI said Moderate, human agrees
                "final_level": "High"        # AI said Moderate, human corrects to High
            },
            "comment": "AI underestimated complexity. Patient has multiple comorbidities requiring more intensive management.",
            "accuracy": "Incorrect - Underestimated"
        }
    ]
    
    # Choose feedback based on prediction complexity
    if prediction["final_mdm"]["level"] == "High":
        feedback = feedback_scenarios[0]
    else:
        feedback = feedback_scenarios[1]
    
    print(f"👨‍⚕️ Validator: {feedback['validator']}")
    print(f"📝 Comment: {feedback['comment']}")
    print(f"✅ Overall Accuracy: {feedback['accuracy']}")
    print()
    
    print("Corrections made:")
    corrections = feedback['corrections']
    original_levels = {
        "problems_level": prediction["problems"]["level"],
        "data_level": prediction["data"]["level"], 
        "risk_level": prediction["risk"]["level"],
        "final_level": prediction["final_mdm"]["level"]
    }
    
    for element, corrected_level in corrections.items():
        original_level = original_levels[element]
        if original_level != corrected_level:
            print(f"   🔄 {element.replace('_', ' ').title()}: {original_level} → {corrected_level}")
        else:
            print(f"   ✅ {element.replace('_', ' ').title()}: {original_level} (confirmed)")
    
    return feedback

def demonstrate_system_learning(feedbacks):
    """Demonstrate how the system learns from feedback"""
    print("🧠 SYSTEM LEARNING DEMONSTRATION")
    print("=" * 60)
    
    print("Analyzing feedback patterns...")
    print()
    
    # Simulate learning insights
    insights = [
        "📊 Common Pattern: AI tends to underestimate Problems complexity in patients with multiple comorbidities",
        "📈 Accuracy Trend: 94.2% overall accuracy, improved from 89.1% last month",
        "🎯 Focus Area: Cardiovascular cases show highest discrepancy rate (12%)",
        "🔧 Prompt Update: Added emphasis on comorbidity interaction assessment"
    ]
    
    for insight in insights:
        print(insight)
    
    print()
    print("🔄 Recommended Actions:")
    print("   1. Update prompt template to better assess comorbidity interactions")
    print("   2. Add specific cardiovascular complexity guidelines") 
    print("   3. Implement few-shot examples of corrected high-complexity cases")
    print("   4. Schedule prompt optimization review in 2 weeks")

def main():
    """Run the complete demonstration"""
    print("🚀 MDM LEVEL PREDICTION SYSTEM - LIVE DEMONSTRATION")
    print("=" * 80)
    print()
    
    # Create sample patients
    patients = create_sample_patients()
    
    # Demonstrate with the first patient (most complex case)
    patient = patients[0]
    
    print(f"📋 PATIENT CASE: {patient['guarantor_id']}")
    print(f"📅 Date of Service: {patient['dos']}")
    print()
    print("Clinical Scenario:")
    print(patient['progress_notes'][:300] + "...")
    print()
    print("=" * 80)
    print()
    
    # Step 1: Text Preprocessing
    demonstrate_text_preprocessing(patient)
    print("=" * 80)
    print()
    
    # Step 2: MDM Prediction
    prediction = demonstrate_mdm_prediction(patient)
    display_mdm_results(prediction)
    print("=" * 80)
    print()
    
    # Step 3: Human Validation
    feedback = demonstrate_validation_workflow(prediction)
    print("=" * 80)
    print()
    
    # Step 4: System Learning
    demonstrate_system_learning([feedback])
    print("=" * 80)
    print()
    
    # Step 5: Create Excel file
    excel_file = create_sample_excel_file()
    print("=" * 80)
    print()
    
    print("🎉 DEMONSTRATION COMPLETE!")
    print()
    print("📁 Files Created:")
    print(f"   - {excel_file} (sample patient data)")
    print()
    print("🚀 Next Steps to Run the Full System:")
    print("   1. Set up PostgreSQL database")
    print("   2. Configure OpenAI API key in .env file")
    print("   3. Run: ./start.sh (starts backend)")
    print("   4. Run: cd frontend && npm start (starts UI)")
    print("   5. Upload the sample Excel file through the web interface")

if __name__ == "__main__":
    main()
