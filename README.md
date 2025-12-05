# StackPrompt - AI-Powered Prompt Generator

Generate comprehensive, tailored prompts for full-stack development projects using AI. Simply select your tech stack and describe your project to get detailed implementation guides.

## 🌟 Features

- **🎯 Smart Tech Stack Selection**: Choose from popular frontend, backend, and database technologies
- **🤖 Multiple AI Providers**: Supports OpenAI, Anthropic Claude, and Google Gemini
- **📝 Two Prompt Modes**:
  - **Separate Prompts**: Individual guides for frontend, backend, and database
  - **Full-Stack Mode**: Complete end-to-end implementation guide
- **⚡ Simple Architecture**: No database, no complexity - just pure prompt generation
- **🎨 Beautiful UI**: Modern, responsive interface with dark mode
- **🔄 Automatic Fallback**: If one AI provider fails, automatically tries others

## 🚀 Quick Start

### Prerequisites

- Python 3.9+ (for backend)
- Node.js 18+ (for frontend)
- At least one AI API key (OpenAI, Anthropic, or Google)

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your API keys:
```env
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
DEFAULT_AI_PROVIDER=openai
```

4. Run the backend:
```bash
python main.py
```

Backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. Set up environment variables:
```bash
cp .env.example .env
```

4. Run the frontend:
```bash
npm run dev
# or
yarn dev
```

Frontend will be available at `http://localhost:3000`

## 📖 Usage

1. Open `http://localhost:3000` in your browser
2. Select your tech stack:
   - Frontend (React, Vue.js, Next.js, etc.)
   - Backend (FastAPI, Express.js, Django, etc.)
   - Database (PostgreSQL, MongoDB, MySQL, etc.)
3. Describe your project requirements (minimum 20 characters)
4. Choose prompt type:
   - **Separate Prompts**: Get 3 detailed prompts (Frontend, Backend, Database)
   - **Full-Stack**: Get 3 comprehensive guides (Frontend Implementation, Backend+Database, End-to-End Deployment)
5. Click "Generate Prompts"
6. Copy and use your AI-generated prompts!

## 🏗️ Architecture

### Backend (`backend/main.py`)
- Single-file FastAPI application (~370 lines)
- No database - stateless prompt generation
- Multi-provider AI support with automatic fallback
- CORS enabled for frontend integration

### Frontend
- Next.js 14 with App Router
- Simple API proxy to backend
- Beautiful UI with TailwindCSS + ShadCN
- Dark mode support

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **OpenAI API** - GPT models
- **Anthropic API** - Claude models
- **Google Gemini API** - Gemini models
- **Pydantic** - Data validation

### Frontend
- **Next.js 14** - React framework
- **TailwindCSS** - Styling
- **ShadCN UI** - Component library
- **Framer Motion** - Animations

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Key Endpoints

#### `GET /api/tech-stacks`
Get available technology options

#### `POST /api/generate`
Generate separate prompts for frontend, backend, and database

**Request:**
```json
{
  "frontend": "React",
  "backend": "FastAPI",
  "database": "PostgreSQL",
  "requirements": "Build a task management app with user authentication",
  "ai_provider": "openai"
}
```

#### `POST /api/generate-full-stack`
Generate comprehensive full-stack implementation guides

Returns 3 detailed prompts:
1. Frontend Implementation
2. Backend + Database Integration
3. End-to-End Deployment Guide

## 🎯 Supported Technologies

### Frontend Options
React, Vue.js, Angular, Next.js, Svelte, Nuxt.js, Remix, Solid.js

### Backend Options
FastAPI, Express.js, NestJS, Django, Flask, Spring Boot, Ruby on Rails, Laravel

### Database Options
PostgreSQL, MongoDB, MySQL, SQLite, Redis, Cassandra, DynamoDB, Firebase

## 🔑 Environment Variables

### Backend
```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
DEFAULT_AI_PROVIDER=openai
```

### Frontend
```env
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## 🚀 Deployment

### Backend
Deploy the single `main.py` file to any Python hosting service:
- Heroku
- Railway
- Render
- AWS Lambda
- Google Cloud Run

### Frontend
Deploy to any Next.js hosting:
- Vercel (recommended)
- Netlify
- AWS Amplify

## 📝 Example Output

When you generate prompts, you'll receive:

**Separate Mode:**
- **Frontend Prompt**: Complete UI/UX implementation guide with component structure, state management, styling, and best practices
- **Backend Prompt**: API development guide with endpoints, authentication, validation, and security
- **Database Prompt**: Schema design, migrations, indexing, and optimization strategies

**Full-Stack Mode:**
- **Frontend Implementation**: Comprehensive frontend development guide
- **Backend + Database**: Complete backend with database integration
- **End-to-End Guide**: Deployment, DevOps, monitoring, and maintenance

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT

## 🙏 Acknowledgments

- OpenAI for GPT models
- Anthropic for Claude models
- Google for Gemini models
- FastAPI and Next.js communities

---

**Made with ❤️ by developers, for developers**
