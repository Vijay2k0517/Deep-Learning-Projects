# StackPrompt Backend - Project Structure

Complete backend system for AI-powered prompt generation.

## 📁 Directory Structure

```
backend/
├── src/
│   ├── __init__.py
│   │
│   ├── config/
│   │   └── settings.py           # Application configuration & environment variables
│   │
│   ├── db/
│   │   └── database.py           # Database connection & session management
│   │
│   ├── models/
│   │   ├── models.py             # SQLAlchemy models (SQLite/PostgreSQL)
│   │   └── mongodb_models.py     # MongoDB document schemas
│   │
│   ├── schemas/
│   │   └── validation.py         # Pydantic schemas for request/response validation
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ai_service.py         # AI provider integration (OpenAI, Anthropic, Gemini)
│   │   ├── prompt_service.py     # Prompt generation service
│   │   └── database_service.py   # Database operations service
│   │
│   ├── controllers/
│   │   ├── __init__.py
│   │   └── prompt_controller.py  # Business logic controllers
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── prompt_routes.py      # Prompt generation & management routes
│   │   └── tech_routes.py        # Tech stack information routes
│   │
│   ├── middlewares/
│   │   ├── __init__.py
│   │   ├── error_handler.py      # Global error handling
│   │   ├── rate_limiter.py       # Rate limiting middleware
│   │   └── logging_middleware.py # Request/response logging
│   │
│   ├── templates/
│   │   └── prompt_templates.py   # Prompt template engine
│   │
│   └── utils/
│       ├── __init__.py
│       └── tech_stacks.py        # Available tech stack options
│
├── examples/
│   ├── example_request.json      # Sample API request
│   └── example_response.json     # Sample API response
│
├── main.py                       # FastAPI application entry point
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment variables template
├── .gitignore                    # Git ignore rules
├── README.md                     # Project documentation
├── DEPLOYMENT.md                 # Deployment instructions
└── PROJECT_STRUCTURE.md          # This file
```

## 🏗 Architecture Overview

### Layer 1: Routes (`src/routes/`)
- **Purpose**: Define API endpoints and HTTP methods
- **Responsibility**: Route handling, request/response models
- **Files**:
  - `prompt_routes.py`: `/api/generate`, `/api/save`, `/api/history`
  - `tech_routes.py`: `/api/tech-stacks`

### Layer 2: Controllers (`src/controllers/`)
- **Purpose**: Handle business logic and orchestration
- **Responsibility**: Coordinate between services, handle errors
- **Files**:
  - `prompt_controller.py`: Prompt generation and management logic

### Layer 3: Services (`src/services/`)
- **Purpose**: Core business logic and external integrations
- **Responsibility**: AI generation, database operations, prompt building
- **Files**:
  - `ai_service.py`: OpenAI, Anthropic, Gemini integration
  - `prompt_service.py`: Prompt generation orchestration
  - `database_service.py`: Database CRUD operations

### Layer 4: Models (`src/models/`)
- **Purpose**: Data models and database schemas
- **Responsibility**: Define data structures
- **Files**:
  - `models.py`: SQLAlchemy models
  - `mongodb_models.py`: MongoDB document schemas

### Supporting Layers:

- **Templates** (`src/templates/`): Prompt template engine
- **Middlewares** (`src/middlewares/`): Cross-cutting concerns (errors, logging, rate limiting)
- **Utils** (`src/utils/`): Helper functions and constants
- **Config** (`src/config/`): Application configuration

## 🔄 Data Flow

### Prompt Generation Flow:

```
1. Client Request → Route (prompt_routes.py)
   ↓
2. Validation → Pydantic Schema (schemas/validation.py)
   ↓
3. Controller → Business Logic (prompt_controller.py)
   ↓
4. Service Layer:
   - Prompt Service → Build templates (templates/prompt_templates.py)
   - AI Service → Generate with AI provider (services/ai_service.py)
   ↓
5. Response → Controller → Route → Client
```

### Save Prompt Flow:

```
1. Client Request → Route
   ↓
2. Validation → Controller
   ↓
3. Database Service → Save to DB (services/database_service.py)
   ↓
4. Response → Client
```

## 📊 Database Schema

### SQL Models (SQLite/PostgreSQL):

**users**
- id (Primary Key)
- email (Unique)
- username (Unique)
- created_at
- updated_at

**projects**
- id (Primary Key)
- user_id (Foreign Key → users.id)
- title
- created_at
- updated_at

**generated_prompts**
- id (Primary Key)
- project_id (Foreign Key → projects.id)
- selected_frontend
- selected_backend
- selected_database
- requirements
- frontend_prompt
- backend_prompt
- database_prompt
- ai_provider
- created_at

### MongoDB Collections:

- `generated_prompts`: Same fields as SQL model
- `projects`: Same fields as SQL model
- `users`: Same fields as SQL model

## 🔌 API Endpoints

### POST /api/generate
- **Purpose**: Generate AI prompts
- **Request**: Tech stack selections + requirements
- **Response**: Three generated prompts

### GET /api/tech-stacks
- **Purpose**: Get available tech options
- **Response**: Lists of frontend, backend, database options

### POST /api/save
- **Purpose**: Save generated prompt
- **Request**: Full prompt data
- **Response**: Saved prompt ID

### GET /api/history
- **Purpose**: Get saved prompts
- **Query Params**: project_id, limit, offset
- **Response**: List of saved prompts

## 🛠 Key Technologies

- **Framework**: FastAPI
- **Database**: SQLite (default), PostgreSQL, MongoDB
- **Validation**: Pydantic
- **AI Providers**: OpenAI, Anthropic (Claude), Google Gemini
- **Rate Limiting**: SlowAPI
- **ORM**: SQLAlchemy (async)
- **MongoDB Driver**: Motor (async)

## 🔐 Security Features

- Input validation (Pydantic)
- Rate limiting (50 requests/day default)
- CORS configuration
- Environment-based configuration
- Error handling without exposing internals

## 📝 Notes

- All database operations are async
- Supports multiple database backends
- Modular architecture for easy extension
- Production-ready error handling
- Comprehensive logging

