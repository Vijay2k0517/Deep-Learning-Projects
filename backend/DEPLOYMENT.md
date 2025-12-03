# Deployment Guide for StackPrompt Backend

This guide covers deployment instructions for Render, Railway, and Vercel Serverless.

## Prerequisites

- Git repository with your code
- API keys for your chosen AI providers (OpenAI, Anthropic, or Google)
- Database (SQLite for MVP, PostgreSQL or MongoDB for production)

---

## 🚀 Render Deployment

### Step 1: Prepare Your Repository

1. Ensure all code is committed and pushed to your Git repository
2. Verify `requirements.txt` is in the root directory
3. Create a `render.yaml` file (optional, for Infrastructure as Code)

### Step 2: Create Render Web Service

1. Go to [Render Dashboard](https://dashboard.render.com)
2. Click **"New +"** → **"Web Service"**
3. Connect your Git repository
4. Configure the service:
   - **Name**: stackprompt-backend
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Step 3: Configure Environment Variables

In Render dashboard, add these environment variables:

```bash
ENVIRONMENT=production
DEBUG=False
PORT=8000

# Database (choose one)
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql+psycopg2://user:password@host:5432/dbname

# Or for SQLite (not recommended for production)
# DATABASE_TYPE=sqlite
# DATABASE_URL=sqlite+aiosqlite:///./stackprompt.db

# AI Providers
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
DEFAULT_AI_PROVIDER=openai

# Rate Limiting
RATE_LIMIT_PER_DAY=50

# Security
SECRET_KEY=your-secret-key-here
```

### Step 4: Add PostgreSQL Database (Recommended)

1. In Render Dashboard, click **"New +"** → **"PostgreSQL"**
2. Create database and copy connection string
3. Update `DATABASE_URL` in environment variables

### Step 5: Deploy

1. Click **"Create Web Service"**
2. Render will build and deploy your application
3. Your API will be available at `https://your-app.onrender.com`

### Render Configuration File (Optional)

Create `render.yaml`:

```yaml
services:
  - type: web
    name: stackprompt-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn main:app --host 0.0.0.0 --port $PORT
    envVars:
      - key: ENVIRONMENT
        value: production
      - key: DATABASE_TYPE
        value: postgresql
      - key: DEFAULT_AI_PROVIDER
        value: openai

databases:
  - name: stackprompt-db
    databaseName: stackprompt
    user: stackprompt
```

---

## 🚂 Railway Deployment

### Step 1: Install Railway CLI (Optional)

```bash
npm install -g @railway/cli
```

### Step 2: Create Railway Project

1. Go to [Railway Dashboard](https://railway.app)
2. Click **"New Project"** → **"Deploy from GitHub repo"**
3. Select your repository

### Step 3: Configure Environment Variables

In Railway dashboard, go to **Variables** tab and add:

```bash
ENVIRONMENT=production
DEBUG=False
PORT=$PORT

# Database
DATABASE_TYPE=postgresql
DATABASE_URL=$DATABASE_URL

# AI Providers
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
DEFAULT_AI_PROVIDER=openai

# Rate Limiting
RATE_LIMIT_PER_DAY=50

# Security
SECRET_KEY=your-secret-key-here
```

### Step 4: Add PostgreSQL Database

1. In Railway, click **"+ New"** → **"Database"** → **"Add PostgreSQL"**
2. Railway automatically provides `DATABASE_URL` environment variable

### Step 5: Configure Start Command

In Railway settings, set:
- **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Step 6: Deploy

Railway will automatically detect Python and deploy. Your API will be available at the provided Railway domain.

---

## ▲ Vercel Serverless Deployment

### Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

### Step 2: Create Vercel Configuration

Create `vercel.json`:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "main.py"
    }
  ],
  "env": {
    "PYTHON_VERSION": "3.11"
  }
}
```

### Step 3: Create Requirements File for Vercel

Ensure `requirements.txt` is in the root directory.

### Step 4: Deploy to Vercel

```bash
# Login to Vercel
vercel login

# Deploy
vercel

# For production
vercel --prod
```

### Step 5: Configure Environment Variables

In Vercel dashboard:

1. Go to your project → **Settings** → **Environment Variables**
2. Add all required environment variables (same as Render/Railway)

### Step 6: Configure Serverless Function

Create `api/index.py` (optional alternative):

```python
from main import app

# Vercel serverless handler
handler = app
```

**Note**: FastAPI works with Vercel, but consider using Vercel's serverless function format for better optimization.

---

## 🔧 General Deployment Notes

### Database Migration

For SQL databases, run migrations after deployment:

```bash
# Using Alembic (if configured)
alembic upgrade head
```

Or manually initialize tables on first startup (current implementation).

### Health Check Endpoints

Your API includes health check endpoints:
- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /docs` - API documentation (Swagger)

### CORS Configuration

Update CORS settings in `main.py` for production:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend-domain.com"],  # Specific domains
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
```

### Environment-Specific Settings

Create separate environment files:
- `.env.production` - Production settings
- `.env.staging` - Staging settings
- `.env.local` - Local development

### Monitoring and Logging

Consider adding:
- Error tracking (Sentry)
- Application monitoring (Datadog, New Relic)
- Log aggregation (Logtail, Papertrail)

---

## 🐳 Docker Deployment (Alternative)

Create `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_TYPE=postgresql
      - DATABASE_URL=postgresql+psycopg2://user:pass@db:5432/stackprompt
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      - db

  db:
    image: postgres:15
    environment:
      - POSTGRES_USER=stackprompt
      - POSTGRES_PASSWORD=password
      - POSTGRES_DB=stackprompt
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

Deploy:
```bash
docker-compose up -d
```

---

## ✅ Post-Deployment Checklist

- [ ] Verify all environment variables are set
- [ ] Test health check endpoint (`/health`)
- [ ] Test API documentation (`/docs`)
- [ ] Test prompt generation endpoint (`/api/generate`)
- [ ] Configure custom domain (if needed)
- [ ] Set up SSL/HTTPS (usually automatic)
- [ ] Configure CORS for frontend domain
- [ ] Set up monitoring and alerts
- [ ] Test rate limiting functionality
- [ ] Verify database connectivity
- [ ] Test all API endpoints

---

## 🆘 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are in `requirements.txt`
2. **Database Connection**: Verify `DATABASE_URL` format
3. **Port Issues**: Use `$PORT` environment variable (platform-specific)
4. **Timeout Errors**: Increase timeout settings for AI API calls
5. **Rate Limiting**: Verify Redis connection (if using Redis-based rate limiting)

### Logs

Check logs in your deployment platform:
- Render: Dashboard → Service → Logs
- Railway: Dashboard → Deployments → View Logs
- Vercel: Dashboard → Deployments → Functions → Logs

---

## 📚 Additional Resources

- [FastAPI Deployment](https://fastapi.tiangolo.com/deployment/)
- [Render Python Docs](https://render.com/docs/python)
- [Railway Docs](https://docs.railway.app)
- [Vercel Python](https://vercel.com/docs/functions/serverless-functions/runtimes/python)

