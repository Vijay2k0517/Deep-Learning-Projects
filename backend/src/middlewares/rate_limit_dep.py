"""
Rate limiting dependency for FastAPI routes.
"""
from fastapi import Request, HTTPException, status
from slowapi import Limiter
from slowapi.util import get_remote_address
from src.config.settings import settings
import logging

logger = logging.getLogger(__name__)

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)


def get_rate_limit_string() -> str:
    """Get rate limit string based on settings."""
    return f"{settings.rate_limit_per_day}/day"


async def check_rate_limit(request: Request):
    """Dependency to check rate limit."""
    # Note: In-memory rate limiting for simplicity
    # For production, use Redis-based rate limiting
    # This is a simplified version
    pass  # Rate limiting will be handled at route level with decorator

