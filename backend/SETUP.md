# StackPrompt Backend - Setup Guide

Complete setup instructions for the StackPrompt backend system.

## 📋 Prerequisites

- Python 3.11 or higher
- pip (Python package installer)
- Git (optional, for version control)
- API keys for at least one AI provider:
  - OpenAI API key
  - Anthropic API key (optional)
  - Google Gemini API key (optional)

## 🚀 Quick Start

### 1. Clone or Navigate to Project

```bash
cd backend
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
# Copy the example file
cp env.example .env
```

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=sk-your-actual-key-here
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
GOOGLE_API_KEY=your-actual-key-here
DEFAULT_AI_PROVIDER=openai
```

### 5. Run the Server

```bash
python run.py
```

Or directly with uvicorn:

```bash
uvicorn main:app --reload
```

### 6. Verify Installation

Open your browser and visit:
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health
- Root: http://localhost:8000/

## 🗄️ Database Setup

### SQLite (Default - No Setup Required)

SQLite is the default database and requires no additional setup. The database file will be created automatically at `./stackprompt.db`.

### PostgreSQL Setup

1. Install PostgreSQL on your system
2. Create a database:
   ```sql
   CREATE DATABASE stackprompt;
   ```
3. Update `.env`:
   ```env
   DATABASE_TYPE=postgresql
   DATABASE_URL=postgresql+psycopg2://username:password@localhost:5432/stackprompt
   ```
4. Run migrations (if using Alembic):
   ```bash
   alembic upgrade head
   ```

### MongoDB Setup

1. Install MongoDB on your system
2. Start MongoDB service
3. Update `.env`:
   ```env
   DATABASE_TYPE=mongodb
   MONGODB_URL=mongodb://localhost:27017/stackprompt
   ```

## 🔑 API Keys Setup

### OpenAI

1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Add to `.env`:
   ```env
   OPENAI_API_KEY=sk-...
   ```

### Anthropic (Claude)

1. Go to https://console.anthropic.com/
2. Create an API key
3. Add to `.env`:
   ```env
   ANTHROPIC_API_KEY=sk-ant-...
   ```

### Google Gemini

1. Go to https://makersuite.google.com/app/apikey
2. Create an API key
3. Add to `.env`:
   ```env
   GOOGLE_API_KEY=...
   ```

## 🧪 Testing the API

### Using cURL

**Generate Prompts:**
```bash
curl -X POST "http://localhost:8000/api/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "frontend": "React",
    "backend": "FastAPI",
    "database": "PostgreSQL",
    "requirements": "Build a task management app with user authentication"
  }'
```

**Get Tech Stacks:**
```bash
curl "http://localhost:8000/api/tech-stacks"
```

**Get History:**
```bash
curl "http://localhost:8000/api/history?limit=10"
```

### Using Python

```python
import requests

# Generate prompts
response = requests.post(
    "http://localhost:8000/api/generate",
    json={
        "frontend": "React",
        "backend": "FastAPI",
        "database": "PostgreSQL",
        "requirements": "Build a task management app with user authentication"
    }
)
print(response.json())
```

### Using the Interactive Docs

Visit http://localhost:8000/docs for interactive Swagger UI where you can test all endpoints directly.

## 📁 Project Structure

See `PROJECT_STRUCTURE.md` for detailed information about the codebase organization.

## ⚙️ Configuration Options

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ENVIRONMENT` | Environment (development/production) | development |
| `DEBUG` | Enable debug mode | True |
| `HOST` | Server host | 0.0.0.0 |
| `PORT` | Server port | 8000 |
| `DATABASE_TYPE` | Database type (sqlite/postgresql/mongodb) | sqlite |
| `DATABASE_URL` | Database connection string | - |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `ANTHROPIC_API_KEY` | Anthropic API key | - |
| `GOOGLE_API_KEY` | Google Gemini API key | - |
| `DEFAULT_AI_PROVIDER` | Default AI provider | openai |
| `RATE_LIMIT_PER_DAY` | Rate limit per day | 50 |
| `LOG_LEVEL` | Logging level | INFO |

## 🔧 Troubleshooting

### Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Database Connection Errors

**Problem:** Cannot connect to database

**Solutions:**
- **SQLite**: Check file permissions
- **PostgreSQL**: Verify connection string, database exists, and credentials
- **MongoDB**: Ensure MongoDB service is running

### AI Provider Errors

**Problem:** AI generation fails

**Solutions:**
- Verify API key is correct in `.env`
- Check API key has sufficient credits/quota
- Verify internet connection
- Check API provider status

### Port Already in Use

**Problem:** `Address already in use`

**Solution:**
```bash
# Change port in .env
PORT=8001

# Or find and kill the process using the port
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# macOS/Linux:
lsof -ti:8000 | xargs kill -9
```

## 📚 Next Steps

1. **Customize Templates**: Edit `src/templates/prompt_templates.py` to customize prompt templates
2. **Add More Tech Stacks**: Update `src/utils/tech_stacks.py` with additional options
3. **Configure CORS**: Update CORS settings in `main.py` for your frontend domain
4. **Deploy**: See `DEPLOYMENT.md` for deployment instructions

## 🆘 Getting Help

- Check API documentation at `/docs` endpoint
- Review error logs in console
- Check `PROJECT_STRUCTURE.md` for architecture details
- Review `DEPLOYMENT.md` for production setup

## ✅ Verification Checklist

- [ ] Python 3.11+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed successfully
- [ ] `.env` file created with API keys
- [ ] Server starts without errors
- [ ] Can access `/docs` endpoint
- [ ] Health check (`/health`) returns success
- [ ] Can generate prompts via API

## 🎯 Example Workflow

1. Start the server:
   ```bash
   python run.py
   ```

2. Open browser to http://localhost:8000/docs

3. Test `/api/tech-stacks` endpoint - should return available options

4. Test `/api/generate` endpoint with sample data:
   ```json
   {
     "frontend": "React",
     "backend": "FastAPI",
     "database": "PostgreSQL",
     "requirements": "Build a task management app with user authentication, project creation, and task assignment"
   }
   ```

5. Verify response contains three generated prompts

6. Test `/api/save` to save a generated prompt

7. Test `/api/history` to retrieve saved prompts

---

**You're all set!** 🎉 The backend is ready for development and can be integrated with your frontend application.

