"""
Configuration settings for the FastAPI backend
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    # API Keys
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    GOOGLE_CLOUD_PROJECT: str = os.getenv("GOOGLE_CLOUD_PROJECT", "")
    
    # Cloud Storage (REQUIRED - as per original design)
    GCS_BUCKET_NAME: str = os.getenv("GCS_BUCKET_NAME", "")
    # Optional: Path to service account JSON key file for GCS authentication
    # If not set, will try to use Application Default Credentials (ADC)
    GOOGLE_APPLICATION_CREDENTIALS: str = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "")
    
    # Database
    MONGODB_URI: str = os.getenv("MONGODB_URI", "")
    MONGODB_DB_NAME: str = os.getenv("MONGODB_DB_NAME", "failure_copilot")
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY", "")
    PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME", "failure-logs")
    PINECONE_ENVIRONMENT: str = os.getenv("PINECONE_ENVIRONMENT", "")
    
    # BigQuery (OPTIONAL - for analytics/metrics only)
    BIGQUERY_DATASET: str = os.getenv("BIGQUERY_DATASET", "")
    BIGQUERY_TABLE: str = os.getenv("BIGQUERY_TABLE", "analyses")
    
    # Frontend URL for CORS
    FRONTEND_URL: str = "http://localhost:3000"
    
    # CORS - computed property
    def get_allowed_origins(self) -> List[str]:
        """Get allowed origins for CORS."""
        origins = [
            "http://localhost:3000",
            "http://localhost:3001",
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
        ]
        if self.FRONTEND_URL and self.FRONTEND_URL not in origins:
            origins.append(self.FRONTEND_URL)
        return origins
    
    # Chunking settings
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    
    # Gemini settings
    GEMINI_MODEL: str = "gemini-1.5-pro"
    GEMINI_TEMPERATURE: float = 0.3
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

