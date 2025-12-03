"""
Database service for managing prompts and projects.
Supports both SQL and MongoDB.
"""
from typing import List, Optional, Dict, Any
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.models.models import GeneratedPrompt, Project, User
from src.models.mongodb_models import GeneratedPromptMongo, ProjectMongo
from src.db.database import get_mongodb
from src.config.settings import settings
import logging

logger = logging.getLogger(__name__)


class DatabaseService:
    """Service for database operations."""
    
    async def save_prompt_sql(
        self,
        db: AsyncSession,
        frontend: str,
        backend: str,
        database: str,
        requirements: str,
        frontend_prompt: str,
        backend_prompt: str,
        database_prompt: str,
        ai_provider: Optional[str] = None,
        project_id: Optional[int] = None
    ) -> GeneratedPrompt:
        """Save generated prompt to SQL database."""
        prompt = GeneratedPrompt(
            project_id=project_id,
            selected_frontend=frontend,
            selected_backend=backend,
            selected_database=database,
            requirements=requirements,
            frontend_prompt=frontend_prompt,
            backend_prompt=backend_prompt,
            database_prompt=database_prompt,
            ai_provider=ai_provider
        )
        
        db.add(prompt)
        await db.commit()
        await db.refresh(prompt)
        
        return prompt
    
    async def save_prompt_mongodb(
        self,
        frontend: str,
        backend: str,
        database: str,
        requirements: str,
        frontend_prompt: str,
        backend_prompt: str,
        database_prompt: str,
        ai_provider: Optional[str] = None,
        project_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """Save generated prompt to MongoDB."""
        db = get_mongodb()
        
        if db is None:
            raise ValueError("MongoDB not initialized")
        
        prompt_data = GeneratedPromptMongo(
            project_id=project_id,
            selected_frontend=frontend,
            selected_backend=backend,
            selected_database=database,
            requirements=requirements,
            frontend_prompt=frontend_prompt,
            backend_prompt=backend_prompt,
            database_prompt=database_prompt,
            ai_provider=ai_provider
        )
        
        result = await db.generated_prompts.insert_one(prompt_data.dict())
        
        # Fetch and return the saved document
        saved_prompt = await db.generated_prompts.find_one({"_id": result.inserted_id})
        if saved_prompt:
            saved_prompt["id"] = str(saved_prompt["_id"])
        return saved_prompt
    
    async def get_prompts_sql(
        self,
        db: AsyncSession,
        project_id: Optional[int] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[GeneratedPrompt]:
        """Get prompts from SQL database."""
        query = select(GeneratedPrompt)
        
        if project_id:
            query = query.where(GeneratedPrompt.project_id == project_id)
        
        query = query.order_by(GeneratedPrompt.created_at.desc())
        query = query.limit(limit).offset(offset)
        
        result = await db.execute(query)
        return result.scalars().all()
    
    async def get_prompts_mongodb(
        self,
        project_id: Optional[str] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[Dict[str, Any]]:
        """Get prompts from MongoDB."""
        db = get_mongodb()
        
        if db is None:
            raise ValueError("MongoDB not initialized")
        
        filter_dict = {}
        if project_id:
            filter_dict["project_id"] = project_id
        
        cursor = db.generated_prompts.find(filter_dict)
        cursor = cursor.sort("created_at", -1)
        cursor = cursor.skip(offset).limit(limit)
        
        prompts = await cursor.to_list(length=limit)
        
        # Convert ObjectId to string
        for prompt in prompts:
            prompt["id"] = str(prompt["_id"])
            if "project_id" in prompt and prompt["project_id"]:
                prompt["project_id"] = str(prompt["project_id"])
        
        return prompts
    
    async def save_prompt(
        self,
        db: Optional[AsyncSession],
        frontend: str,
        backend: str,
        database: str,
        requirements: str,
        frontend_prompt: str,
        backend_prompt: str,
        database_prompt: str,
        ai_provider: Optional[str] = None,
        project_id: Optional[int] = None
    ) -> Any:
        """Save prompt using appropriate database type."""
        if settings.database_type == "mongodb":
            return await self.save_prompt_mongodb(
                frontend, backend, database, requirements,
                frontend_prompt, backend_prompt, database_prompt,
                ai_provider, str(project_id) if project_id else None
            )
        else:
            if db is None:
                raise ValueError("Database session required for SQL databases")
            return await self.save_prompt_sql(
                db, frontend, backend, database, requirements,
                frontend_prompt, backend_prompt, database_prompt,
                ai_provider, project_id
            )
    
    async def get_prompts(
        self,
        db: Optional[AsyncSession],
        project_id: Optional[int] = None,
        limit: int = 50,
        offset: int = 0
    ) -> List[Any]:
        """Get prompts using appropriate database type."""
        if settings.database_type == "mongodb":
            return await self.get_prompts_mongodb(
                str(project_id) if project_id else None,
                limit, offset
            )
        else:
            if db is None:
                raise ValueError("Database session required for SQL databases")
            return await self.get_prompts_sql(db, project_id, limit, offset)


# Global database service instance
db_service = DatabaseService()

