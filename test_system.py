#!/usr/bin/env python3
"""
Simple test script to verify MDM Level Prediction System components
"""

import sys
import os
import asyncio
from pathlib import Path

# Add the app directory to Python path
sys.path.append(str(Path(__file__).parent / "app"))

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing module imports...")
    
    try:
        from app.core.config import settings
        print("✅ Configuration module imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import configuration: {e}")
        return False
    
    try:
        from app.models.models import Patient, MDMPrediction, Feedback
        print("✅ Database models imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import models: {e}")
        return False
    
    try:
        from app.schemas.schemas import PatientCreate, MDMPredictionCreate
        print("✅ Pydantic schemas imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import schemas: {e}")
        return False
    
    try:
        from app.services.mdm_service import MDMService
        print("✅ MDM service imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import MDM service: {e}")
        return False
    
    try:
        from app.utils.text_preprocessing import preprocess_medical_text
        print("✅ Text preprocessing utilities imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import text preprocessing: {e}")
        return False
    
    return True

def test_text_preprocessing():
    """Test text preprocessing functionality"""
    print("\n🧪 Testing text preprocessing...")
    
    try:
        from app.utils.text_preprocessing import preprocess_medical_text, remove_phi
        
        # Test basic preprocessing
        test_text = "Patient BP 120/80, HR 72, WBC 8.5"
        processed = preprocess_medical_text(test_text)
        print(f"✅ Text preprocessing: {test_text} -> {processed}")
        
        # Test PHI removal
        phi_text = "Patient SSN 123-45-6789, phone 555-123-4567"
        cleaned = remove_phi(phi_text)
        print(f"✅ PHI removal: {phi_text} -> {cleaned}")
        
        return True
    except Exception as e:
        print(f"❌ Text preprocessing test failed: {e}")
        return False

def test_configuration():
    """Test configuration loading"""
    print("\n🧪 Testing configuration...")
    
    try:
        from app.core.config import settings
        
        print(f"✅ Database URL: {settings.database_url}")
        print(f"✅ OpenAI Model: {settings.openai_model}")
        print(f"✅ Debug Mode: {settings.debug}")
        print(f"✅ MDM Accuracy Threshold: {settings.mdm_accuracy_threshold}")
        
        return True
    except Exception as e:
        print(f"❌ Configuration test failed: {e}")
        return False

def test_schema_validation():
    """Test Pydantic schema validation"""
    print("\n🧪 Testing schema validation...")
    
    try:
        from app.schemas.schemas import PatientCreate, MDMElement, MDMPredictionBase
        from datetime import datetime
        
        # Test patient creation
        patient_data = {
            "guarantor_id": "TEST001",
            "dos": datetime.now(),
            "progress_notes": "Test patient encounter"
        }
        
        patient = PatientCreate(**patient_data)
        print(f"✅ Patient schema validation: {patient.guarantor_id}")
        
        # Test MDM element
        mdm_element = MDMElement(
            level="Moderate",
            justification="Test justification",
            guideline_reference="AMA MDM Table 1, 2023"
        )
        print(f"✅ MDM element validation: {mdm_element.level}")
        
        return True
    except Exception as e:
        print(f"❌ Schema validation test failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🚀 MDM Level Prediction System - Component Test")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_text_preprocessing,
        test_configuration,
        test_schema_validation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! System components are working correctly.")
        print("\n🚀 Next steps:")
        print("1. Copy env.example to .env and configure your settings")
        print("2. Set up PostgreSQL database")
        print("3. Run './start.sh' to start the backend")
        print("4. Run 'cd frontend && npm start' to start the frontend")
        return 0
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
