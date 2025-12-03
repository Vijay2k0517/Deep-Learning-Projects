"""
StackPrompt Backend - Main Application
FastAPI application for AI-powered prompt generation.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from contextlib import asynccontextmanager
import logging

from src.routes import prompt_routes, tech_routes
from src.middlewares.error_handler import (
    validation_exception_handler,
    http_exception_handler,
    custom_exception_handler,
    general_exception_handler,
    CustomHTTPException
)
from src.middlewares.rate_limiter import rate_limit_handler, limiter
from slowapi.errors import RateLimitExceeded
from src.middlewares.logging_middleware import LoggingMiddleware
from src.db.database import init_database, close_database
from src.config.settings import settings

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    # Startup
    logger.info("Starting StackPrompt backend...")
    logger.info(f"Environment: {settings.environment}")
    logger.info(f"Database type: {settings.database_type}")
    
    try:
        await init_database()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}")
        raise
    
    yield
    
    # Shutdown
    logger.info("Shutting down StackPrompt backend...")
    await close_database()
    logger.info("Database connections closed")


# Create FastAPI app
app = FastAPI(
    title="StackPrompt API",
    description="AI-powered prompt generator for developers",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add logging middleware
app.add_middleware(LoggingMiddleware)

# Add rate limiter (configured in app state for slowapi)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, rate_limit_handler)

# Add error handlers
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(CustomHTTPException, custom_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)

# Include routers
app.include_router(prompt_routes.router)
app.include_router(tech_routes.router)


@app.get("/", tags=["Health"])
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "StackPrompt API is running",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "environment": settings.environment,
        "database_type": settings.database_type
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )

