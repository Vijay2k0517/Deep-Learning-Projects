"""
Database models for SQL databases (SQLite/PostgreSQL).
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from src.db.database import Base


class User(Base):
    """User model."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    projects = relationship("Project", back_populates="user", cascade="all, delete-orphan")


class Project(Base):
    """Project model for storing user projects."""
    __tablename__ = "projects"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=True, index=True)
    title = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="projects")
    prompts = relationship("GeneratedPrompt", back_populates="project", cascade="all, delete-orphan")


class GeneratedPrompt(Base):
    """Generated prompt model."""
    __tablename__ = "generated_prompts"
    
    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=True, index=True)
    
    # Tech stack selections
    selected_frontend = Column(String(100), nullable=False)
    selected_backend = Column(String(100), nullable=False)
    selected_database = Column(String(100), nullable=False)
    requirements = Column(Text, nullable=False)
    
    # Generated prompts
    frontend_prompt = Column(Text, nullable=False)
    backend_prompt = Column(Text, nullable=False)
    database_prompt = Column(Text, nullable=False)
    
    # Metadata
    ai_provider = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    project = relationship("Project", back_populates="prompts")

