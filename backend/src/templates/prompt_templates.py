"""
Prompt templates for different tech stacks.
"""
from typing import Dict


class PromptTemplates:
    """Template builder for AI prompts."""
    
    # Base templates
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

    # Tech-specific enhancements
    TECH_ENHANCEMENTS: Dict[str, Dict[str, str]] = {
        "React": {
            "frontend": "Include React hooks, Context API, and modern React patterns. Consider using React Router for navigation."
        },
        "Vue.js": {
            "frontend": "Include Vue 3 Composition API, Pinia for state management, and Vue Router."
        },
        "Next.js": {
            "frontend": "Include Next.js App Router, Server Components, API routes, and optimization features."
        },
        "FastAPI": {
            "backend": "Include FastAPI async patterns, Pydantic models, dependency injection, and automatic API docs."
        },
        "Express.js": {
            "backend": "Include Express middleware, route handlers, and common Express patterns."
        },
        "NestJS": {
            "backend": "Include NestJS modules, controllers, services, dependency injection, and decorators."
        },
        "PostgreSQL": {
            "database": "Include PostgreSQL-specific features like JSONB, full-text search, and advanced indexing."
        },
        "MongoDB": {
            "database": "Include MongoDB collections, indexing, aggregation pipelines, and document design."
        }
    }
    
    @classmethod
    def build_frontend_prompt(cls, tech: str, requirements: str) -> str:
        """Build frontend prompt from template."""
        enhancement = cls.TECH_ENHANCEMENTS.get(tech, {}).get("frontend", "")
        
        prompt = cls.FRONTEND_BASE.format(
            tech=tech,
            requirements=requirements
        )
        
        if enhancement:
            prompt += f"\n\nTech-specific focus:\n{enhancement}"
        
        return prompt
    
    @classmethod
    def build_backend_prompt(cls, tech: str, requirements: str) -> str:
        """Build backend prompt from template."""
        enhancement = cls.TECH_ENHANCEMENTS.get(tech, {}).get("backend", "")
        
        prompt = cls.BACKEND_BASE.format(
            tech=tech,
            requirements=requirements
        )
        
        if enhancement:
            prompt += f"\n\nTech-specific focus:\n{enhancement}"
        
        return prompt
    
    @classmethod
    def build_database_prompt(cls, tech: str, requirements: str) -> str:
        """Build database prompt from template."""
        enhancement = cls.TECH_ENHANCEMENTS.get(tech, {}).get("database", "")
        
        prompt = cls.DATABASE_BASE.format(
            tech=tech,
            requirements=requirements
        )
        
        if enhancement:
            prompt += f"\n\nTech-specific focus:\n{enhancement}"
        
        return prompt

