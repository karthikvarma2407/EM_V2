from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    # Database
    database_url: str = "postgresql://user:password@localhost:5432/mdm_prediction_db"
    
    # OpenAI
    openai_api_key: str = "your_openai_api_key_here"
    openai_model: str = "gpt-4"
    
    # Redis
    redis_url: str = "redis://localhost:6379/0"
    
    # Application
    secret_key: str = "your_secret_key_here"
    debug: bool = True
    log_level: str = "INFO"
    
    # Medical Text Processing
    spacy_model: str = "en_core_web_sm"
    
    # MDM Configuration
    mdm_accuracy_threshold: float = 0.98
    
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
