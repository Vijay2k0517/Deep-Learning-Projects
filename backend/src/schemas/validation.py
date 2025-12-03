"""
Pydantic schemas for request/response validation.
"""
from pydantic import BaseModel, Field, field_validator
from typing import Optional
from datetime import datetime


class GenerateRequest(BaseModel):
    """Request schema for prompt generation."""
    frontend: str = Field(..., min_length=1, description="Frontend technology")
    backend: str = Field(..., min_length=1, description="Backend technology")
    database: str = Field(..., min_length=1, description="Database technology")
    requirements: str = Field(..., min_length=20, description="Project requirements (min 20 chars)")
    ai_provider: Optional[str] = Field(None, description="Optional AI provider override")
    
    @field_validator('requirements')
    @classmethod
    def validate_requirements(cls, v: str) -> str:
        """Validate requirements length."""
        if len(v.strip()) < 20:
            raise ValueError('Requirements must be at least 20 characters long')
        return v.strip()


class GenerateResponse(BaseModel):
    """Response schema for prompt generation."""
    success: bool = Field(True, description="Operation success status")
    data: dict = Field(..., description="Generated prompts")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class SavePromptRequest(BaseModel):
    """Request schema for saving a prompt."""
    frontend: str = Field(..., description="Frontend technology")
    backend: str = Field(..., description="Backend technology")
    database: str = Field(..., description="Database technology")
    requirements: str = Field(..., description="Project requirements")
    frontend_prompt: str = Field(..., description="Generated frontend prompt")
    backend_prompt: str = Field(..., description="Generated backend prompt")
    database_prompt: str = Field(..., description="Generated database prompt")
    ai_provider: Optional[str] = Field(None, description="AI provider used")
    project_id: Optional[int] = Field(None, description="Optional project ID")


class TechStacksResponse(BaseModel):
    """Response schema for tech stacks."""
    frontend: list[str] = Field(..., description="Available frontend technologies")
    backend: list[str] = Field(..., description="Available backend technologies")
    database: list[str] = Field(..., description="Available database technologies")


class PromptHistoryItem(BaseModel):
    """Schema for a single prompt history item."""
    id: str = Field(..., description="Prompt ID")
    selected_frontend: str
    selected_backend: str
    selected_database: str
    requirements: str
    frontend_prompt: str
    backend_prompt: str
    database_prompt: str
    ai_provider: Optional[str]
    created_at: datetime


class HistoryResponse(BaseModel):
    """Response schema for prompt history."""
    success: bool = Field(True)
    data: list[PromptHistoryItem] = Field(..., description="List of saved prompts")
    count: int = Field(..., description="Total count")
    limit: int = Field(..., description="Limit applied")
    offset: int = Field(..., description="Offset applied")

