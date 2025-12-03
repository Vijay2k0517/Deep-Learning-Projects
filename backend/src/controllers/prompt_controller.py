"""
Controllers for prompt-related endpoints.
"""
from typing import Optional
from fastapi import Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.prompt_service import prompt_service
from src.services.database_service import db_service
from src.schemas.validation import (
    GenerateRequest,
    GenerateResponse,
    SavePromptRequest,
    HistoryResponse,
    PromptHistoryItem
)
from src.db.database import get_db_session
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class PromptController:
    """Controller for prompt operations."""
    
    async def generate_prompts(
        self,
        request: GenerateRequest,
        db: Optional[AsyncSession] = None
    ) -> GenerateResponse:
        """
        Generate AI prompts based on tech stack and requirements.
        
        Args:
            request: GenerateRequest with tech stack and requirements
            db: Optional database session
        
        Returns:
            GenerateResponse with generated prompts
        """
        try:
            # Generate prompts
            prompts = await prompt_service.generate_prompts(
                frontend=request.frontend,
                backend=request.backend,
                database=request.database,
                requirements=request.requirements,
                ai_provider=request.ai_provider
            )
            
            return GenerateResponse(
                success=True,
                data=prompts,
                timestamp=datetime.utcnow()
            )
        
        except ValueError as e:
            logger.error(f"Validation error: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(e)
            )
        except Exception as e:
            logger.error(f"Error generating prompts: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to generate prompts. Please try again."
            )
    
    async def save_prompt(
        self,
        request: SavePromptRequest,
        db: Optional[AsyncSession] = None
    ) -> dict:
        """
        Save generated prompt to database.
        
        Args:
            request: SavePromptRequest with prompt data
            db: Optional database session
        
        Returns:
            Success response with saved prompt ID
        """
        try:
            saved_prompt = await db_service.save_prompt(
                db=db,
                frontend=request.frontend,
                backend=request.backend,
                database=request.database,
                requirements=request.requirements,
                frontend_prompt=request.frontend_prompt,
                backend_prompt=request.backend_prompt,
                database_prompt=request.database_prompt,
                ai_provider=request.ai_provider,
                project_id=request.project_id
            )
            
            prompt_id = saved_prompt.id if hasattr(saved_prompt, 'id') else str(saved_prompt.get('id', saved_prompt.get('_id')))
            
            return {
                "success": True,
                "message": "Prompt saved successfully",
                "id": str(prompt_id)
            }
        
        except Exception as e:
            logger.error(f"Error saving prompt: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to save prompt. Please try again."
            )
    
    async def get_history(
        self,
        project_id: Optional[int] = None,
        limit: int = 50,
        offset: int = 0,
        db: Optional[AsyncSession] = None
    ) -> HistoryResponse:
        """
        Get saved prompts history.
        
        Args:
            project_id: Optional project ID to filter by
            limit: Maximum number of results
            offset: Offset for pagination
            db: Optional database session
        
        Returns:
            HistoryResponse with list of prompts
        """
        try:
            prompts = await db_service.get_prompts(
                db=db,
                project_id=project_id,
                limit=limit,
                offset=offset
            )
            
            # Convert to response format
            prompt_items = []
            for prompt in prompts:
                if hasattr(prompt, 'id'):
                    # SQL model
                    prompt_items.append(PromptHistoryItem(
                        id=str(prompt.id),
                        selected_frontend=prompt.selected_frontend,
                        selected_backend=prompt.selected_backend,
                        selected_database=prompt.selected_database,
                        requirements=prompt.requirements,
                        frontend_prompt=prompt.frontend_prompt,
                        backend_prompt=prompt.backend_prompt,
                        database_prompt=prompt.database_prompt,
                        ai_provider=prompt.ai_provider,
                        created_at=prompt.created_at
                    ))
                else:
                    # MongoDB document
                    prompt_items.append(PromptHistoryItem(
                        id=prompt.get('id', str(prompt.get('_id'))),
                        selected_frontend=prompt['selected_frontend'],
                        selected_backend=prompt['selected_backend'],
                        selected_database=prompt['selected_database'],
                        requirements=prompt['requirements'],
                        frontend_prompt=prompt['frontend_prompt'],
                        backend_prompt=prompt['backend_prompt'],
                        database_prompt=prompt['database_prompt'],
                        ai_provider=prompt.get('ai_provider'),
                        created_at=prompt['created_at']
                    ))
            
            return HistoryResponse(
                success=True,
                data=prompt_items,
                count=len(prompt_items),
                limit=limit,
                offset=offset
            )
        
        except Exception as e:
            logger.error(f"Error fetching history: {str(e)}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to fetch prompt history. Please try again."
            )


# Global controller instance
prompt_controller = PromptController()

