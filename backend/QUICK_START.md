# StackPrompt Backend - Quick Start Guide

Get your backend running in 5 minutes!

## ⚡ Quick Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
```bash
# Copy environment template
cp env.example .env

# Edit .env and add at least ONE AI API key:
OPENAI_API_KEY=sk-your-key-here
# OR
ANTHROPIC_API_KEY=sk-ant-your-key-here
# OR  
GOOGLE_API_KEY=your-key-here
```

### 3. Start Server
```bash
python run.py
```

### 4. Test It!
Open your browser: http://localhost:8000/docs

## 🧪 Quick Test

### Using cURL:
```bash
curl -X POST "http://localhost:8000/api/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "frontend": "React",
    "backend": "FastAPI",
    "database": "PostgreSQL",
    "requirements": "Build a simple todo app with authentication"
  }'
```

### Using Swagger UI:
1. Go to http://localhost:8000/docs
2. Click on `POST /api/generate`
3. Click "Try it out"
4. Enter your data and click "Execute"

## 📋 What You Get

✅ **4 API Endpoints:**
- `POST /api/generate` - Generate AI prompts
- `GET /api/tech-stacks` - Get tech options
- `POST /api/save` - Save prompts
- `GET /api/history` - Get saved prompts

✅ **3 Database Options:**
- SQLite (default, works immediately)
- PostgreSQL (for production)
- MongoDB (NoSQL option)

✅ **3 AI Providers:**
- OpenAI GPT
- Anthropic Claude
- Google Gemini

✅ **Automatic Documentation:**
- Swagger UI at `/docs`
- ReDoc at `/redoc`

## 🔧 Next Steps

1. **Customize** - Edit tech stacks in `src/utils/tech_stacks.py`
2. **Deploy** - See `DEPLOYMENT.md` for production setup
3. **Integrate** - Connect your frontend to the API

## 📚 More Info

- **Full Setup**: See `SETUP.md`
- **Deployment**: See `DEPLOYMENT.md`
- **Architecture**: See `PROJECT_STRUCTURE.md`
- **Summary**: See `BACKEND_SUMMARY.md`

## 🆘 Troubleshooting

**Problem: Import errors**
```bash
pip install -r requirements.txt --force-reinstall
```

**Problem: API key error**
- Check `.env` file exists
- Verify API key is correct
- Ensure at least one provider is configured

**Problem: Port in use**
- Change `PORT=8001` in `.env`
- Or kill the process using port 8000

---

**That's it!** Your backend is ready to generate AI prompts! 🎉

