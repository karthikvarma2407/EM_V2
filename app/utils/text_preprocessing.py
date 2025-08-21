import re
import logging
from typing import Optional
from datetime import datetime

logger = logging.getLogger(__name__)


def preprocess_medical_text(text: str) -> str:
    """
    Preprocess medical text for LLM input
    
    Args:
        text: Raw medical text
        
    Returns:
        Cleaned and normalized text
    """
    if not text or not isinstance(text, str):
        return "Not provided"
    
    try:
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text.strip())
        
        # Remove common PHI patterns (basic implementation)
        text = remove_phi(text)
        
        # Normalize common medical abbreviations
        text = normalize_medical_abbreviations(text)
        
        # Clean up punctuation
        text = clean_punctuation(text)
        
        # Truncate if too long (LLM context limits)
        if len(text) > 4000:
            text = text[:4000] + "... [truncated]"
        
        return text
        
    except Exception as e:
        logger.error(f"Error preprocessing text: {str(e)}")
        return text  # Return original text if preprocessing fails


def remove_phi(text: str) -> str:
    """
    Remove or anonymize Protected Health Information
    
    Args:
        text: Text containing potential PHI
        
    Returns:
        Text with PHI removed/anonymized
    """
    # Basic PHI removal - in production, use more sophisticated tools
    
    # Remove SSN patterns
    text = re.sub(r'\b\d{3}-\d{2}-\d{4}\b', '[SSN]', text)
    text = re.sub(r'\b\d{9}\b', '[SSN]', text)
    
    # Remove phone numbers
    text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)
    
    # Remove email addresses
    text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL]', text)
    
    # Remove dates (keep medical dates but anonymize personal dates)
    # This is a simplified approach - in production, use more context-aware methods
    text = re.sub(r'\b(19|20)\d{2}-\d{2}-\d{2}\b', '[DATE]', text)
    
    return text


def normalize_medical_abbreviations(text: str) -> str:
    """
    Normalize common medical abbreviations for consistency
    
    Args:
        text: Text with medical abbreviations
        
    Returns:
        Text with normalized abbreviations
    """
    # Common medical abbreviation mappings
    abbreviations = {
        r'\bBP\b': 'blood pressure',
        r'\bHR\b': 'heart rate',
        r'\bRR\b': 'respiratory rate',
        r'\bT\b': 'temperature',
        r'\bO2\b': 'oxygen',
        r'\bWBC\b': 'white blood cell count',
        r'\bRBC\b': 'red blood cell count',
        r'\bHgb\b': 'hemoglobin',
        r'\bHct\b': 'hematocrit',
        r'\bNa\b': 'sodium',
        r'\bK\b': 'potassium',
        r'\bCl\b': 'chloride',
        r'\bCO2\b': 'carbon dioxide',
        r'\bBUN\b': 'blood urea nitrogen',
        r'\bCr\b': 'creatinine',
        r'\bGluc\b': 'glucose',
        r'\bCXR\b': 'chest x-ray',
        r'\bEKG\b': 'electrocardiogram',
        r'\bECG\b': 'electrocardiogram',
        r'\bCT\b': 'computed tomography',
        r'\bMRI\b': 'magnetic resonance imaging',
        r'\bUS\b': 'ultrasound',
        r'\bIV\b': 'intravenous',
        r'\bPO\b': 'by mouth',
        r'\bPRN\b': 'as needed',
        r'\bQD\b': 'daily',
        r'\bBID\b': 'twice daily',
        r'\bTID\b': 'three times daily',
        r'\bQID\b': 'four times daily',
        r'\bQHS\b': 'at bedtime',
        r'\bAC\b': 'before meals',
        r'\bPC\b': 'after meals',
    }
    
    for pattern, replacement in abbreviations.items():
        text = re.sub(pattern, replacement, text, flags=re.IGNORECASE)
    
    return text


def clean_punctuation(text: str) -> str:
    """
    Clean up punctuation for better LLM processing
    
    Args:
        text: Text with punctuation
        
    Returns:
        Text with cleaned punctuation
    """
    # Remove multiple periods
    text = re.sub(r'\.{2,}', '.', text)
    
    # Remove multiple spaces
    text = re.sub(r' {2,}', ' ', text)
    
    # Clean up line breaks
    text = re.sub(r'\n+', ' ', text)
    
    # Ensure proper sentence endings
    text = re.sub(r'([.!?])\s*([A-Z])', r'\1 \2', text)
    
    return text


def extract_lab_values(text: str) -> dict:
    """
    Extract lab values from text using regex patterns
    
    Args:
        text: Text containing lab values
        
    Returns:
        Dictionary of lab values and their results
    """
    lab_values = {}
    
    # Common lab patterns
    lab_patterns = {
        'hemoglobin': r'(?i)(hemoglobin|hgb|hb)\s*[:=]?\s*(\d+\.?\d*)',
        'hematocrit': r'(?i)(hematocrit|hct)\s*[:=]?\s*(\d+\.?\d*)',
        'sodium': r'(?i)(sodium|na)\s*[:=]?\s*(\d+)',
        'potassium': r'(?i)(potassium|k)\s*[:=]?\s*(\d+\.?\d*)',
        'glucose': r'(?i)(glucose|gluc)\s*[:=]?\s*(\d+)',
        'creatinine': r'(?i)(creatinine|cr)\s*[:=]?\s*(\d+\.?\d*)',
        'wbc': r'(?i)(wbc|white blood cell count)\s*[:=]?\s*(\d+\.?\d*)',
    }
    
    for lab_name, pattern in lab_patterns.items():
        matches = re.findall(pattern, text)
        if matches:
            # Take the first match
            lab_values[lab_name] = matches[0][1]
    
    return lab_values


def extract_medications(text: str) -> list:
    """
    Extract medication names from text
    
    Args:
        text: Text containing medications
        
    Returns:
        List of medication names
    """
    # Basic medication extraction - in production, use more sophisticated NLP
    medications = []
    
    # Common medication patterns
    med_patterns = [
        r'\b[A-Z][a-z]+(?:[-\s][A-Z][a-z]+)*\s+(?:tablet|capsule|injection|cream|ointment|drops)\b',
        r'\b[A-Z][a-z]+(?:[-\s][A-Z][a-z]+)*\s+\d+(?:mg|mcg|g|ml|units)\b',
    ]
    
    for pattern in med_patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        medications.extend(matches)
    
    # Remove duplicates and clean up
    medications = list(set([med.strip() for med in medications if med.strip()]))
    
    return medications


def validate_date_format(date_str: str) -> Optional[datetime]:
    """
    Validate and parse date strings
    
    Args:
        date_str: Date string to validate
        
    Returns:
        Parsed datetime object or None if invalid
    """
    date_formats = [
        '%Y-%m-%d',
        '%m/%d/%Y',
        '%m-%d-%Y',
        '%Y/%m/%d',
        '%d/%m/%Y',
        '%d-%m-%Y'
    ]
    
    for fmt in date_formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue
    
    return None
