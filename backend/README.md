# StackPrompt Backend - Simplified

A streamlined single-file FastAPI application for AI-powered prompt generation.

## Features

- ✨ Single-file architecture for simplicity
- 🤖 Multi-provider AI support (OpenAI, Anthropic Claude, Google Gemini)
- 🚀 Fast and lightweight
- 📝 Comprehensive prompt generation for frontend, backend, and database
- 🔄 Automatic provider fallback

## Quick Start

### Prerequisites

- Python 3.9+
- At least one AI provider API key (OpenAI, Anthropic, or Google)

### Installation

1. Clone the repository and navigate to the backend directory:

```bash
cd backend
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set up environment variables:

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API keys
```

4. Run the server:

```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### GET `/`

Health check endpoint

### GET `/api/tech-stacks`

Get available frontend, backend, and database technology options

### POST `/api/generate`

Generate AI-powered prompts based on tech stack selections

**Request Body:**

```json
{
  "frontend": "React",
  "backend": "FastAPI",
  "database": "PostgreSQL",
  "requirements": "Build a social media platform with user authentication and real-time messaging",
  "ai_provider": "openai"
}
```

**Response:**

```json
{
  "success": true,
  "data": {
    "frontendPrompt": "...",
    "backendPrompt": "...",
    "databasePrompt": "..."
  },
  "timestamp": "2025-12-04T10:30:00"
}
```

## Environment Variables

| Variable              | Description                                | Required                |
| --------------------- | ------------------------------------------ | ----------------------- |
| `OPENAI_API_KEY`      | OpenAI API key                             | At least one            |
| `ANTHROPIC_API_KEY`   | Anthropic (Claude) API key                 | At least one            |
| `GOOGLE_API_KEY`      | Google (Gemini) API key                    | At least one            |
| `DEFAULT_AI_PROVIDER` | Default provider (openai/anthropic/gemini) | No (defaults to openai) |

## Supported Tech Stacks

### Frontend

React, Vue.js, Angular, Next.js, Svelte, Nuxt.js, Remix, Solid.js

### Backend

FastAPI, Express.js, NestJS, Django, Flask, Spring Boot, Ruby on Rails, Laravel

### Database

PostgreSQL, MongoDB, MySQL, SQLite, Redis, Cassandra, DynamoDB, Firebase

## Architecture

The entire backend is contained in a single `main.py` file for simplicity:

- No database - stateless prompt generation
- No complex folder structure
- Easy to understand and modify
- Fast deployment

## Development

Run with auto-reload:

```bash
python main.py
```

Or use uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## License

MIT
