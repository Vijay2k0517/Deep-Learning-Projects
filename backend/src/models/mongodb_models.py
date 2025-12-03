"""
MongoDB models/schemas.
"""
from typing import Optional, Dict, Any
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserMongo(BaseModel):
    """User document schema for MongoDB."""
    email: EmailStr
    username: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None


class ProjectMongo(BaseModel):
    """Project document schema for MongoDB."""
    user_id: Optional[str] = None
    title: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None


class GeneratedPromptMongo(BaseModel):
    """Generated prompt document schema for MongoDB."""
    project_id: Optional[str] = None
    
    # Tech stack selections
    selected_frontend: str
    selected_backend: str
    selected_database: str
    requirements: str
    
    # Generated prompts
    frontend_prompt: str
    backend_prompt: str
    database_prompt: str
    
    # Metadata
    ai_provider: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

