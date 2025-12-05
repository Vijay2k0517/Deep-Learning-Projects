"""
StackPrompt Backend - Simplified Single-File Application
FastAPI application for AI-powered prompt generation.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, field_validator
from typing import Optional, Literal
import openai
from anthropic import Anthropic
import google.generativeai as genai
import logging
import os
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# ============================================================================
# CONFIGURATION
# ============================================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
DEFAULT_AI_PROVIDER = os.getenv("DEFAULT_AI_PROVIDER", "openai")

# Initialize AI clients
openai_client = openai.OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None
anthropic_client = Anthropic(api_key=ANTHROPIC_API_KEY) if ANTHROPIC_API_KEY else None
gemini_model = None
if GOOGLE_API_KEY:
    genai.configure(api_key=GOOGLE_API_KEY)
    gemini_model = genai.GenerativeModel('gemini-pro')

# ============================================================================
# TECH STACK OPTIONS
# ============================================================================

FRONTEND_OPTIONS = [
    "React", "Vue.js", "Angular", "Next.js", "Svelte", "Nuxt.js", "Remix", "Solid.js"
]

BACKEND_OPTIONS = [
    "FastAPI", "Express.js", "NestJS", "Django", "Flask", "Spring Boot", "Ruby on Rails", "Laravel"
]

DATABASE_OPTIONS = [
    "PostgreSQL", "MongoDB", "MySQL", "SQLite", "Redis", "Cassandra", "DynamoDB", "Firebase"
]

# ============================================================================
# PYDANTIC SCHEMAS
# ============================================================================

class GenerateRequest(BaseModel):
    """Request schema for prompt generation."""
    frontend: str = Field(..., min_length=1, description="Frontend technology")
    backend: str = Field(..., min_length=1, description="Backend technology")
    database: str = Field(..., min_length=1, description="Database technology")
    requirements: str = Field(..., min_length=20, description="Project requirements (min 20 chars)")
    ai_provider: Optional[str] = Field(None, description="Optional AI provider override")
    
    @field_validator('requirements')
    @classmethod
    def validate_requirements(cls, v: str) -> str:
        if len(v.strip()) < 20:
            raise ValueError('Requirements must be at least 20 characters long')
        return v.strip()


class GenerateResponse(BaseModel):
    """Response schema for prompt generation."""
    success: bool = Field(True, description="Operation success status")
    data: dict = Field(..., description="Generated prompts")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class TechStacksResponse(BaseModel):
    """Response schema for tech stacks."""
    frontend: list[str] = Field(..., description="Available frontend technologies")
    backend: list[str] = Field(..., description="Available backend technologies")
    database: list[str] = Field(..., description="Available database technologies")

# ============================================================================
# PROMPT TEMPLATES
# ============================================================================

FRONTEND_BASE = """Generate a comprehensive frontend development prompt for a web application using {tech}.

Project Requirements:
{requirements}

Please provide:
1. Complete project structure
2. Component architecture
3. State management approach
4. Styling strategy
5. Build configuration
6. Development workflow
7. Best practices and conventions

Focus on:
- Modern development practices
- Scalable architecture
- Performance optimization
- Accessibility
- Responsive design
- Code organization
"""

BACKEND_BASE = """Generate a comprehensive backend development prompt for a web application using {tech}.

Project Requirements:
{requirements}

Please provide:
1. Project structure and organization
2. API architecture (REST/GraphQL)
3. Authentication and authorization
4. Data validation and sanitization
5. Error handling strategy
6. Database integration
7. Security best practices
8. Testing approach
9. Deployment configuration

Focus on:
- Clean architecture principles
- Scalability
- Security
- Performance
- Maintainability
- API design best practices
"""

DATABASE_BASE = """Generate a comprehensive database schema and configuration prompt for a web application using {tech}.

Project Requirements:
{requirements}

Please provide:
1. Database schema design
2. Table/collection structures
3. Relationships and constraints
4. Indexing strategy
5. Migration scripts
6. Query optimization
7. Backup and recovery
8. Security considerations

Focus on:
- Normalization (if applicable)
- Performance optimization
- Data integrity
- Scalability
- Best practices for {tech}
"""

TECH_ENHANCEMENTS = {
    "React": {"frontend": "Include React hooks, Context API, and modern React patterns. Consider using React Router for navigation."},
    "Vue.js": {"frontend": "Include Vue 3 Composition API, Pinia for state management, and Vue Router."},
    "Next.js": {"frontend": "Include Next.js App Router, Server Components, API routes, and optimization features."},
    "FastAPI": {"backend": "Include FastAPI async patterns, Pydantic models, dependency injection, and automatic API docs."},
    "Express.js": {"backend": "Include Express middleware, route handlers, and common Express patterns."},
    "NestJS": {"backend": "Include NestJS modules, controllers, services, dependency injection, and decorators."},
    "PostgreSQL": {"database": "Include PostgreSQL-specific features like JSONB, full-text search, and advanced indexing."},
    "MongoDB": {"database": "Include MongoDB collections, indexing, aggregation pipelines, and document design."}
}

# ============================================================================
# AI SERVICE FUNCTIONS
# ============================================================================

async def generate_with_openai(prompt: str) -> str:
    """Generate response using OpenAI."""
    if not openai_client:
        raise ValueError("OpenAI API key not configured")
    
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4-turbo-preview",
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


async def generate_with_anthropic(prompt: str) -> str:
    """Generate response using Anthropic Claude."""
    if not anthropic_client:
        raise ValueError("Anthropic API key not configured")
    
    try:
        message = anthropic_client.messages.create(
            model="claude-3-opus-20240229",
            max_tokens=2000,
            temperature=0.7,
            messages=[{"role": "user", "content": prompt}]
        )
        return message.content[0].text
    except Exception as e:
        logger.error(f"Anthropic API error: {str(e)}")
        raise


async def generate_with_gemini(prompt: str) -> str:
    """Generate response using Google Gemini."""
    if not gemini_model:
        raise ValueError("Google API key not configured")
    
    try:
        response = gemini_model.generate_content(
            prompt,
            generation_config={"temperature": 0.7, "max_output_tokens": 2000}
        )
        return response.text
    except Exception as e:
        logger.error(f"Gemini API error: {str(e)}")
        raise


async def generate_ai_response(prompt: str, provider: Optional[str] = None) -> str:
    """Generate AI response using specified provider or default."""
    provider = provider or DEFAULT_AI_PROVIDER
    
    try:
        if provider == "openai":
            return await generate_with_openai(prompt)
        elif provider == "anthropic":
            return await generate_with_anthropic(prompt)
        elif provider == "gemini":
            return await generate_with_gemini(prompt)
        else:
            raise ValueError(f"Unsupported AI provider: {provider}")
    except Exception as e:
        logger.error(f"AI generation failed with {provider}: {str(e)}")
        # Fallback to another provider if available
        if provider != "openai" and openai_client:
            logger.info("Falling back to OpenAI")
            return await generate_with_openai(prompt)
        elif provider != "anthropic" and anthropic_client:
            logger.info("Falling back to Anthropic")
            return await generate_with_anthropic(prompt)
        elif provider != "gemini" and gemini_model:
            logger.info("Falling back to Gemini")
            return await generate_with_gemini(prompt)
        raise

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def build_prompt(base_template: str, tech: str, requirements: str, prompt_type: str) -> str:
    """Build a prompt from template with enhancements."""
    enhancement = TECH_ENHANCEMENTS.get(tech, {}).get(prompt_type, "")
    prompt = base_template.format(tech=tech, requirements=requirements)
    if enhancement:
        prompt += f"\n\nTech-specific focus:\n{enhancement}"
    return prompt

# ============================================================================
# FASTAPI APP
# ============================================================================

app = FastAPI(
    title="StackPrompt API",
    description="AI-powered prompt generator for developers",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# API ROUTES
# ============================================================================

@app.get("/", tags=["Health"])
async def root():
    """Root endpoint - API health check."""
    return {
        "message": "StackPrompt API is running",
        "version": "1.0.0",
        "status": "healthy"
    }


@app.get("/api/tech-stacks", response_model=TechStacksResponse, tags=["Tech Stacks"])
async def get_tech_stacks():
    """Get available tech stack options."""
    return TechStacksResponse(
        frontend=FRONTEND_OPTIONS,
        backend=BACKEND_OPTIONS,
        database=DATABASE_OPTIONS
    )


@app.post("/api/generate", response_model=GenerateResponse, tags=["Prompts"])
async def generate_prompts(body: GenerateRequest):
    """Generate AI prompts based on tech stack selections and requirements."""
    try:
        logger.info(f"Generating prompts for {body.frontend}, {body.backend}, {body.database}")
        
        # Build prompts from templates
        frontend_template = build_prompt(FRONTEND_BASE, body.frontend, body.requirements, "frontend")
        backend_template = build_prompt(BACKEND_BASE, body.backend, body.requirements, "backend")
        database_template = build_prompt(DATABASE_BASE, body.database, body.requirements, "database")
        
        # Generate AI-enhanced prompts
        frontend_prompt = await generate_ai_response(frontend_template, body.ai_provider)
        backend_prompt = await generate_ai_response(backend_template, body.ai_provider)
        database_prompt = await generate_ai_response(database_template, body.ai_provider)
        
        return GenerateResponse(
            success=True,
            data={
                "frontendPrompt": frontend_prompt,
                "backendPrompt": backend_prompt,
                "databasePrompt": database_prompt
            }
        )
    except Exception as e:
        logger.error(f"Error generating prompts: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate prompts: {str(e)}")


@app.post("/api/generate-full-stack", response_model=GenerateResponse, tags=["Prompts"])
async def generate_full_stack_prompts(body: GenerateRequest):
    """
    Generate 3 comprehensive prompts for full-stack application development:
    1. Frontend prompt - Complete UI/UX implementation
    2. Backend prompt - API, business logic, and database integration
    3. End-to-end prompt - Overall application architecture and deployment
    """
    try:
        logger.info(f"Generating full-stack prompts for {body.frontend}, {body.backend}, {body.database}")
        
        # Frontend Prompt - Comprehensive UI/UX
        frontend_prompt_template = f"""You are tasked with building the complete FRONTEND for a web application.

**Tech Stack:**
- Frontend: {body.frontend}
- Backend API: {body.backend} (will be consumed)
- Database: {body.database} (for reference)

**Project Requirements:**
{body.requirements}

**Your Task - Build Complete Frontend:**

1. **Project Setup & Structure**
   - Initialize {body.frontend} project with modern tooling
   - Set up folder structure (components, pages, services, utils, styles)
   - Configure routing and navigation
   - Set up state management (Context API, Redux, Pinia, etc.)

2. **UI/UX Implementation**
   - Design responsive layouts (mobile-first approach)
   - Create reusable component library
   - Implement all user interfaces based on requirements
   - Add loading states, error handling, and feedback messages
   - Ensure accessibility (ARIA labels, keyboard navigation)

3. **API Integration**
   - Set up API client/service layer
   - Implement authentication flow (if required)
   - Handle API calls with proper error handling
   - Implement data fetching and caching strategies

4. **Styling & Design**
   - Choose and implement styling solution (CSS Modules, Styled Components, Tailwind, etc.)
   - Create consistent design system (colors, typography, spacing)
   - Add animations and transitions
   - Ensure cross-browser compatibility

5. **Performance & Optimization**
   - Implement code splitting and lazy loading
   - Optimize images and assets
   - Add performance monitoring
   - Implement PWA features (if applicable)

6. **Testing & Quality**
   - Set up testing framework (Jest, React Testing Library, Vitest, etc.)
   - Write unit tests for components
   - Add integration tests for critical flows
   - Set up ESLint and Prettier

**Deliverables:**
- Complete, production-ready frontend application
- Well-documented code with comments
- README with setup and run instructions
- Environment configuration files

Generate a detailed, step-by-step implementation guide with code examples."""

        # Backend Prompt - API + Database
        backend_prompt_template = f"""You are tasked with building the complete BACKEND for a web application with DATABASE integration.

**Tech Stack:**
- Backend: {body.backend}
- Database: {body.database}
- Frontend: {body.frontend} (will consume your API)

**Project Requirements:**
{body.requirements}

**Your Task - Build Complete Backend with Database:**

1. **Project Setup & Architecture**
   - Initialize {body.backend} project with best practices
   - Set up clean architecture (controllers, services, models, routes)
   - Configure environment variables and secrets management
   - Set up logging and monitoring

2. **Database Design & Implementation**
   - Design {body.database} schema based on requirements
   - Create database models/collections with relationships
   - Implement migrations (if applicable)
   - Set up indexes for performance
   - Add database connection pooling
   - Implement data validation at database level

3. **API Development**
   - Design RESTful API endpoints (or GraphQL schema)
   - Implement CRUD operations for all entities
   - Add request validation and sanitization
   - Implement proper HTTP status codes and responses
   - Create API documentation (Swagger/OpenAPI)

4. **Business Logic**
   - Implement core business logic and rules
   - Add data transformation and processing
   - Implement search and filtering capabilities
   - Add pagination for list endpoints
   - Create background jobs (if needed)

5. **Security & Authentication**
   - Implement authentication (JWT, sessions, OAuth)
   - Add authorization and role-based access control
   - Secure sensitive data (hashing, encryption)
   - Implement rate limiting
   - Add CORS configuration
   - Prevent common vulnerabilities (SQL injection, XSS, etc.)

6. **Error Handling & Validation**
   - Create centralized error handling
   - Implement input validation
   - Add meaningful error messages
   - Set up error logging and alerting

7. **Testing & Quality**
   - Write unit tests for services
   - Add integration tests for APIs
   - Test database operations
   - Set up CI/CD pipeline

**Deliverables:**
- Complete, production-ready backend API
- Database schema with migrations
- API documentation
- Environment setup guide
- Deployment instructions

Generate a detailed, step-by-step implementation guide with code examples."""

        # End-to-End Full Application Prompt
        fullstack_prompt_template = f"""You are tasked with building a COMPLETE END-TO-END WEB APPLICATION from scratch.

**Tech Stack:**
- Frontend: {body.frontend}
- Backend: {body.backend}
- Database: {body.database}

**Project Requirements:**
{body.requirements}

**Your Task - Build Complete Application (Frontend + Backend + Database + Deployment):**

1. **Project Architecture & Planning**
   - Design overall system architecture
   - Define data models and relationships
   - Plan API contracts between frontend and backend
   - Create user flow diagrams
   - Set up monorepo or separate repositories

2. **Backend Development (with Database)**
   - Set up {body.backend} server
   - Design and implement {body.database} schema
   - Create all RESTful API endpoints
   - Implement authentication and authorization
   - Add business logic and data validation
   - Set up API documentation

3. **Frontend Development**
   - Set up {body.frontend} application
   - Create all UI components and pages
   - Implement routing and navigation
   - Integrate with backend APIs
   - Add state management
   - Implement responsive design

4. **Integration & Communication**
   - Connect frontend to backend APIs
   - Implement real-time features (WebSockets, if needed)
   - Add file upload/download (if needed)
   - Handle authentication flow end-to-end
   - Implement error handling across stack

5. **Features Implementation**
   - Implement all features from requirements
   - Add user authentication and profiles
   - Create dashboards and data visualization
   - Add search and filtering
   - Implement notifications (email, in-app)

6. **DevOps & Deployment**
   - Set up development environment
   - Configure staging and production environments
   - Set up CI/CD pipeline (GitHub Actions, GitLab CI, etc.)
   - Deploy backend (AWS, Heroku, DigitalOcean, etc.)
   - Deploy frontend (Vercel, Netlify, S3, etc.)
   - Deploy database (managed service or self-hosted)
   - Set up domain and SSL certificates

7. **Monitoring & Maintenance**
   - Add application monitoring (logs, metrics)
   - Set up error tracking (Sentry, etc.)
   - Implement analytics
   - Add performance monitoring
   - Set up automated backups

8. **Documentation**
   - Create comprehensive README
   - Document API endpoints
   - Write user guide
   - Add developer documentation
   - Include architecture diagrams

9. **Testing Strategy**
   - Unit tests for both frontend and backend
   - Integration tests for APIs
   - End-to-end tests (Cypress, Playwright)
   - Load testing for performance

10. **Security & Best Practices**
    - Implement security best practices
    - Add input validation everywhere
    - Secure API endpoints
    - Protect against common vulnerabilities
    - Regular security audits

**Deliverables:**
- Fully functional web application (frontend + backend + database)
- Deployed and accessible via URL
- Complete documentation
- Source code with proper Git history
- Automated deployment pipeline
- Monitoring and logging setup

Generate a comprehensive, step-by-step guide to build, deploy, and maintain this complete application with detailed code examples and best practices."""

        # Generate AI responses
        frontend_prompt = await generate_ai_response(frontend_prompt_template, body.ai_provider)
        backend_prompt = await generate_ai_response(backend_prompt_template, body.ai_provider)
        fullstack_prompt = await generate_ai_response(fullstack_prompt_template, body.ai_provider)
        
        return GenerateResponse(
            success=True,
            data={
                "frontendPrompt": frontend_prompt,
                "backendPrompt": backend_prompt,
                "fullStackPrompt": fullstack_prompt
            }
        )
    except Exception as e:
        logger.error(f"Error generating full-stack prompts: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to generate full-stack prompts: {str(e)}")


# ============================================================================
# RUN SERVER
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
