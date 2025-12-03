"""
API routes for tech stack information.
"""
from fastapi import APIRouter
from src.utils.tech_stacks import get_tech_stacks
from src.schemas.validation import TechStacksResponse

router = APIRouter(prefix="/api", tags=["Tech Stacks"])


@router.get("/tech-stacks", response_model=TechStacksResponse)
async def get_tech_stacks_endpoint():
    """
    Get available tech stack options.
    
    Returns lists of supported frontend, backend, and database technologies.
    """
    stacks = get_tech_stacks()
    return TechStacksResponse(
        frontend=stacks["frontend"],
        backend=stacks["backend"],
        database=stacks["database"]
    )

