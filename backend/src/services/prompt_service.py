"""
Service for generating and managing prompts.
"""
from typing import Dict, Optional
from src.services.ai_service import ai_service
from src.templates.prompt_templates import PromptTemplates
import logging

logger = logging.getLogger(__name__)


class PromptService:
    """Service for generating AI prompts."""
    
    def __init__(self):
        self.ai_service = ai_service
        self.templates = PromptTemplates()
    
    async def generate_prompts(
        self,
        frontend: str,
        backend: str,
        database: str,
        requirements: str,
        ai_provider: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Generate frontend, backend, and database prompts.
        
        Args:
            frontend: Selected frontend technology
            backend: Selected backend technology
            database: Selected database technology
            requirements: User's project requirements
            ai_provider: Optional AI provider override
        
        Returns:
            Dictionary with frontendPrompt, backendPrompt, databasePrompt
        """
        try:
            # Build base prompts from templates
            frontend_template = self.templates.build_frontend_prompt(frontend, requirements)
            backend_template = self.templates.build_backend_prompt(backend, requirements)
            database_template = self.templates.build_database_prompt(database, requirements)
            
            # Generate AI-enhanced prompts
            logger.info(f"Generating prompts with provider: {ai_provider or 'default'}")
            
            frontend_prompt = await self.ai_service.generate(
                frontend_template,
                provider=ai_provider
            )
            
            backend_prompt = await self.ai_service.generate(
                backend_template,
                provider=ai_provider
            )
            
            database_prompt = await self.ai_service.generate(
                database_template,
                provider=ai_provider
            )
            
            return {
                "frontendPrompt": frontend_prompt,
                "backendPrompt": backend_prompt,
                "databasePrompt": database_prompt
            }
        
        except Exception as e:
            logger.error(f"Error generating prompts: {str(e)}")
            raise


# Global prompt service instance
prompt_service = PromptService()

