"""
API routes for prompt generation and management.
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional

from src.controllers.prompt_controller import prompt_controller
from src.schemas.validation import (
    GenerateRequest,
    GenerateResponse,
    SavePromptRequest,
    HistoryResponse
)
from src.db.database import get_db_session
from src.middlewares.rate_limiter import limiter, get_rate_limit_string

router = APIRouter(prefix="/api", tags=["Prompts"])


@router.post("/generate", response_model=GenerateResponse)
async def generate_prompts(
    body: GenerateRequest,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Generate AI prompts based on tech stack selections and requirements.
    
    - **frontend**: Selected frontend technology
    - **backend**: Selected backend technology
    - **database**: Selected database technology
    - **requirements**: Project requirements (minimum 20 characters)
    - **ai_provider**: Optional AI provider override (openai, anthropic, gemini)
    """
    return await prompt_controller.generate_prompts(body, db)


@router.post("/save")
async def save_prompt(
    body: SavePromptRequest,
    db: AsyncSession = Depends(get_db_session)
):
    """
    Save a generated prompt to the database.
    
    This endpoint allows you to save generated prompts for later retrieval.
    """
    return await prompt_controller.save_prompt(body, db)


@router.get("/history", response_model=HistoryResponse)
async def get_history(
    project_id: Optional[int] = Query(None, description="Filter by project ID"),
    limit: int = Query(50, ge=1, le=100, description="Maximum number of results"),
    offset: int = Query(0, ge=0, description="Offset for pagination"),
    db: AsyncSession = Depends(get_db_session)
):
    """
    Get saved prompt history.
    
    Retrieve previously saved prompts with optional filtering by project ID.
    Supports pagination with limit and offset parameters.
    """
    return await prompt_controller.get_history(project_id, limit, offset, db)

