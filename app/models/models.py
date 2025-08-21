from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Float, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.database import Base


class Patient(Base):
    __tablename__ = "patients"
    
    id = Column(Integer, primary_key=True, index=True)
    guarantor_id = Column(String(100), unique=True, index=True, nullable=False)
    dos = Column(DateTime, nullable=False)
    progress_notes = Column(Text)
    past_medical_history = Column(Text)
    assessment_and_plan = Column(Text)
    recent_labs = Column(Text)
    current_visit_labs = Column(Text)
    current_visit_medications = Column(Text)
    outpatient_medications = Column(Text)
    non_rad = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    mdm_predictions = relationship("MDMPrediction", back_populates="patient")
    feedback = relationship("Feedback", back_populates="patient")


class MDMPrediction(Base):
    __tablename__ = "mdm_predictions"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    
    # Problems element
    problems_level = Column(String(20), nullable=False)  # Minimal, Low, Moderate, High
    problems_justification = Column(Text, nullable=False)
    problems_guideline_ref = Column(String(100), nullable=False)
    
    # Data element
    data_level = Column(String(20), nullable=False)
    data_justification = Column(Text, nullable=False)
    data_guideline_ref = Column(String(100), nullable=False)
    
    # Risk element
    risk_level = Column(String(20), nullable=False)
    risk_justification = Column(Text, nullable=False)
    risk_guideline_ref = Column(String(100), nullable=False)
    
    # Final MDM
    final_level = Column(String(20), nullable=False)
    final_justification = Column(Text, nullable=False)
    final_guideline_ref = Column(String(100), nullable=False)
    
    # Metadata
    llm_model = Column(String(50), nullable=False)
    llm_prompt_version = Column(String(20), nullable=False)
    confidence_score = Column(Float)
    processing_time = Column(Float)  # seconds
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    patient = relationship("Patient", back_populates="mdm_predictions")
    feedback = relationship("Feedback", back_populates="mdm_prediction")


class Feedback(Base):
    __tablename__ = "feedback"
    
    id = Column(Integer, primary_key=True, index=True)
    mdm_prediction_id = Column(Integer, ForeignKey("mdm_predictions.id"), nullable=False)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    
    # Corrected values
    corrected_problems_level = Column(String(20))
    corrected_data_level = Column(String(20))
    corrected_risk_level = Column(String(20))
    corrected_final_level = Column(String(20))
    
    # Feedback details
    comment = Column(Text)
    validated_by = Column(String(100), nullable=False)
    validation_timestamp = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    mdm_prediction = relationship("MDMPrediction", back_populates="feedback")
    patient = relationship("Patient", back_populates="feedback")


class PromptTemplate(Base):
    __tablename__ = "prompt_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    version = Column(String(20), unique=True, nullable=False)
    template = Column(Text, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    template_metadata = Column(JSON)  # Store additional template info
