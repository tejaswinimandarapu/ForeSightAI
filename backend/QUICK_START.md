# 🚀 Quick Start Guide - Backend

## ✅ All Issues Fixed!

- ✅ Fixed incomplete print statement in Pinecone service
- ✅ Improved error handling for optional services
- ✅ Made Cloud Storage optional in upload endpoint
- ✅ All imports verified
- ✅ No linter errors

## 📋 Step-by-Step Setup

### 1. Navigate to Backend Folder

```bash
cd backend
```

### 2. Create Virtual Environment

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Create `.env` File

Copy `env.example` to `.env`:

**Windows:**
```powershell
Copy-Item env.example .env
```

**Mac/Linux:**
```bash
cp env.example .env
```

### 5. Edit `.env` File

Open `.env` and add at minimum:

```env
# REQUIRED
GEMINI_API_KEY=your-gemini-api-key-here
GOOGLE_CLOUD_PROJECT=your-project-id

# RECOMMENDED (for chat/RAG)
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# OPTIONAL (leave empty if not using)
GCS_BUCKET_NAME=ai-failure-copilot-uploads
BIGQUERY_DATASET=
MONGODB_URI=
```

### 6. Run the Server

```bash
uvicorn main:app --reload --port 8080
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

## 🧪 Quick Test

### Test 1: Health Check

Open browser or use curl:
```
http://localhost:8080/health
```

**Expected:** `{"status": "healthy", "service": "ai-failure-copilot-backend"}`

### Test 2: API Documentation

Open in browser:
```
http://localhost:8080/docs
```

You should see Swagger UI with all endpoints!

### Test 3: Upload Test

Create a file `test.log`:
```
2024-01-01 ERROR Test error message
2024-01-01 INFO Test info message
```

Then test (PowerShell):
```powershell
curl -X POST http://localhost:8080/api/upload -F "file=@test.log"
```

Or use Postman/Thunder Client in VS Code.

## ✅ Verification Checklist

- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip list` shows all packages)
- [ ] `.env` file created with at least `GEMINI_API_KEY`
- [ ] Server starts without errors
- [ ] Health endpoint returns 200
- [ ] `/docs` shows Swagger UI

## 🎯 What Works With Minimal Setup

**With just `GEMINI_API_KEY`:**
- ✅ `/health` - Health check
- ✅ `/api/upload` - File upload (local, no Cloud Storage)
- ✅ `/api/analyze` - AI analysis
- ✅ `/api/predict` - Risk prediction
- ❌ `/api/chat` - Needs Pinecone
- ❌ `/api/embed` - Needs Pinecone

**With `GEMINI_API_KEY` + `PINECONE_API_KEY`:**
- ✅ All endpoints work!

## 🔧 Troubleshooting

### "Module not found"
```bash
pip install -r requirements.txt
```

### "GEMINI_API_KEY is not set"
- Check `.env` file exists
- Check key is correct (no quotes, no spaces)

### "Port 8080 already in use"
```bash
uvicorn main:app --reload --port 8081
```

### "Cloud Storage upload failed"
- This is OK! Cloud Storage is optional
- Upload still works, just stored locally

## 📚 Next Steps

1. ✅ Test all endpoints
2. ✅ Set up frontend (see frontend README)
3. ✅ Deploy to Cloud Run (see `DEPLOYMENT.md`)

## 🎉 Success!

If you see the Swagger UI at `http://localhost:8080/docs`, you're all set! 🚀

