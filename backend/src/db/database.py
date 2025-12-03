"""
Database connection and session management.
Supports SQLite, PostgreSQL, and MongoDB.
"""
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from typing import AsyncGenerator
import motor.motor_asyncio
from src.config.settings import settings
import logging

logger = logging.getLogger(__name__)

# SQLAlchemy Base
Base = declarative_base()

# SQLAlchemy engine and session
engine = None
async_session_maker = None

# MongoDB client
mongodb_client = None
mongodb_db = None


async def init_sql_database():
    """Initialize SQL database (SQLite or PostgreSQL)."""
    global engine, async_session_maker
    
    if settings.database_type in ["sqlite", "postgresql"]:
        engine = create_async_engine(
            settings.database_url,
            echo=settings.debug,
            future=True
        )
        
        async_session_maker = async_sessionmaker(
            engine,
            class_=AsyncSession,
            expire_on_commit=False
        )
        logger.info(f"SQL database initialized: {settings.database_type}")


async def init_mongodb():
    """Initialize MongoDB connection."""
    global mongodb_client, mongodb_db
    
    if settings.database_type == "mongodb":
        mongodb_client = motor.motor_asyncio.AsyncIOMotorClient(settings.mongodb_url)
        mongodb_db = mongodb_client.get_database("stackprompt")
        logger.info("MongoDB initialized")


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Get SQL database session."""
    if async_session_maker is None:
        await init_sql_database()
    
    async with async_session_maker() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


def get_mongodb():
    """Get MongoDB database instance."""
    return mongodb_db


async def init_database():
    """Initialize database based on type."""
    if settings.database_type == "mongodb":
        await init_mongodb()
    else:
        await init_sql_database()
        # Create tables
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)


async def close_database():
    """Close database connections."""
    global engine, mongodb_client
    
    if engine:
        await engine.dispose()
    
    if mongodb_client:
        mongodb_client.close()

