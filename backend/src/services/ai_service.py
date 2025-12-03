"""
AI service for generating prompts using multiple providers.
Supports OpenAI, Anthropic (Claude), and Google Gemini.
"""
from typing import Dict, List, Optional
from src.config.settings import settings
import openai
from anthropic import Anthropic
import google.generativeai as genai
import logging

logger = logging.getLogger(__name__)


class AIService:
    """Service for interacting with AI providers."""
    
    def __init__(self):
        """Initialize AI service with configured providers."""
        # OpenAI
        if settings.openai_api_key:
            openai.api_key = settings.openai_api_key
            self.openai_client = openai.OpenAI(api_key=settings.openai_api_key)
        else:
            self.openai_client = None
        
        # Anthropic
        if settings.anthropic_api_key:
            self.anthropic_client = Anthropic(api_key=settings.anthropic_api_key)
        else:
            self.anthropic_client = None
        
        # Google Gemini
        if settings.google_api_key:
            genai.configure(api_key=settings.google_api_key)
            self.gemini_model = genai.GenerativeModel('gemini-pro')
        else:
            self.gemini_model = None
    
    async def generate_with_openai(self, prompt: str, model: str = "gpt-4-turbo-preview") -> str:
        """Generate response using OpenAI."""
        if not self.openai_client:
            raise ValueError("OpenAI API key not configured")
        
        try:
            response = self.openai_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert software architect and developer."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"OpenAI API error: {str(e)}")
            raise
    
    async def generate_with_anthropic(self, prompt: str, model: str = "claude-3-opus-20240229") -> str:
        """Generate response using Anthropic Claude."""
        if not self.anthropic_client:
            raise ValueError("Anthropic API key not configured")
        
        try:
            message = self.anthropic_client.messages.create(
                model=model,
                max_tokens=2000,
                temperature=0.7,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            return message.content[0].text
        except Exception as e:
            logger.error(f"Anthropic API error: {str(e)}")
            raise
    
    async def generate_with_gemini(self, prompt: str) -> str:
        """Generate response using Google Gemini."""
        if not self.gemini_model:
            raise ValueError("Google API key not configured")
        
        try:
            response = self.gemini_model.generate_content(
                prompt,
                generation_config={
                    "temperature": 0.7,
                    "max_output_tokens": 2000,
                }
            )
            return response.text
        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            raise
    
    async def generate(self, prompt: str, provider: Optional[str] = None) -> str:
        """
        Generate AI response using specified provider or default.
        
        Args:
            prompt: The prompt to send to AI
            provider: AI provider (openai, anthropic, gemini) or None for default
        
        Returns:
            Generated response text
        """
        provider = provider or settings.default_ai_provider
        
        try:
            if provider == "openai":
                return await self.generate_with_openai(prompt)
            elif provider == "anthropic":
                return await self.generate_with_anthropic(prompt)
            elif provider == "gemini":
                return await self.generate_with_gemini(prompt)
            else:
                raise ValueError(f"Unsupported AI provider: {provider}")
        except Exception as e:
            logger.error(f"AI generation failed with {provider}: {str(e)}")
            # Fallback to another provider if available
            if provider != "openai" and self.openai_client:
                logger.info("Falling back to OpenAI")
                return await self.generate_with_openai(prompt)
            elif provider != "anthropic" and self.anthropic_client:
                logger.info("Falling back to Anthropic")
                return await self.generate_with_anthropic(prompt)
            elif provider != "gemini" and self.gemini_model:
                logger.info("Falling back to Gemini")
                return await self.generate_with_gemini(prompt)
            raise


# Global AI service instance
ai_service = AIService()

