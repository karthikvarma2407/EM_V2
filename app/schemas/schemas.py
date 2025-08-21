from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# Patient Schemas
class PatientBase(BaseModel):
    guarantor_id: str = Field(..., description="Unique patient identifier")
    dos: datetime = Field(..., description="Date of service")
    progress_notes: Optional[str] = None
    past_medical_history: Optional[str] = None
    assessment_and_plan: Optional[str] = None
    recent_labs: Optional[str] = None
    current_visit_labs: Optional[str] = None
    current_visit_medications: Optional[str] = None
    outpatient_medications: Optional[str] = None
    non_rad: Optional[str] = None


class PatientCreate(PatientBase):
    pass


class Patient(PatientBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


# MDM Element Schemas
class MDMElement(BaseModel):
    level: str = Field(..., description="MDM level: Minimal, Low, Moderate, High")
    justification: str = Field(..., description="Detailed justification for the level")
    guideline_reference: str = Field(..., description="Reference to AMA guidelines")


class MDMPredictionBase(BaseModel):
    problems: MDMElement
    data: MDMElement
    risk: MDMElement
    final_mdm: MDMElement


class MDMPredictionCreate(MDMPredictionBase):
    patient_id: int
    llm_model: str
    llm_prompt_version: str
    confidence_score: Optional[float] = None
    processing_time: Optional[float] = None


class MDMPrediction(MDMPredictionBase):
    id: int
    patient_id: int
    llm_model: str
    llm_prompt_version: str
    confidence_score: Optional[float] = None
    processing_time: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# Feedback Schemas
class FeedbackBase(BaseModel):
    corrected_problems_level: Optional[str] = None
    corrected_data_level: Optional[str] = None
    corrected_risk_level: Optional[str] = None
    corrected_final_level: Optional[str] = None
    comment: Optional[str] = None
    validated_by: str = Field(..., description="Name/ID of the validator")


class FeedbackCreate(FeedbackBase):
    mdm_prediction_id: int
    patient_id: int


class Feedback(FeedbackBase):
    id: int
    mdm_prediction_id: int
    patient_id: int
    validation_timestamp: datetime
    
    class Config:
        from_attributes = True


# File Upload Schema
class FileUploadResponse(BaseModel):
    filename: str
    total_records: int
    processed_records: int
    failed_records: int
    message: str


# LLM Response Schema
class LLMResponse(BaseModel):
    guarantor_id: str
    dos: str
    problems: MDMElement
    data: MDMElement
    risk: MDMElement
    final_mdm: MDMElement


# Batch Processing Schema
class BatchProcessingRequest(BaseModel):
    file_path: str
    batch_size: int = Field(default=100, description="Number of records to process in parallel")


class BatchProcessingResponse(BaseModel):
    job_id: str
    status: str
    total_records: int
    estimated_completion_time: Optional[str] = None


# Validation Dashboard Schema
class ValidationSummary(BaseModel):
    total_predictions: int
    validated_predictions: int
    accuracy_rate: float
    common_discrepancies: List[dict]
    validation_trends: List[dict]
