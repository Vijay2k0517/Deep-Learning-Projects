"""
Available tech stack options.
"""
FRONTEND_OPTIONS = [
    "React",
    "Vue.js",
    "Angular",
    "Next.js",
    "Svelte",
    "Nuxt.js",
    "Remix",
    "Solid.js"
]

BACKEND_OPTIONS = [
    "FastAPI",
    "Express.js",
    "NestJS",
    "Django",
    "Flask",
    "Spring Boot",
    "Ruby on Rails",
    "Laravel"
]

DATABASE_OPTIONS = [
    "PostgreSQL",
    "MongoDB",
    "MySQL",
    "SQLite",
    "Redis",
    "Cassandra",
    "DynamoDB",
    "Firebase"
]

def get_tech_stacks() -> dict:
    """Get all available tech stack options."""
    return {
        "frontend": FRONTEND_OPTIONS,
        "backend": BACKEND_OPTIONS,
        "database": DATABASE_OPTIONS
    }

