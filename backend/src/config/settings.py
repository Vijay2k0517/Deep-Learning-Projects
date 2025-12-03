"""
Application configuration settings.
"""
from pydantic_settings import BaseSettings
from typing import Literal
import os
from pathlib import Path

# Get the base directory
BASE_DIR = Path(__file__).parent.parent.parent


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Environment
    environment: str = "development"
    debug: bool = True
    
    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Database
    database_type: Literal["sqlite", "postgresql", "mongodb"] = "sqlite"
    database_url: str = "sqlite+aiosqlite:///./stackprompt.db"
    mongodb_url: str = "mongodb://localhost:27017/stackprompt"
    
    # AI Providers
    openai_api_key: str = ""
    anthropic_api_key: str = ""
    google_api_key: str = ""
    default_ai_provider: Literal["openai", "anthropic", "gemini"] = "openai"
    
    # Rate Limiting
    rate_limit_per_day: int = 50
    redis_url: str = "redis://localhost:6379/0"
    
    # Security
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = BASE_DIR / ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

