# 🎯 Next Steps - What to Do Now

## ✅ Current Status

You've opened the `.env` file in Notepad - great! Now you need to fill it in with your API keys.

## 📝 Step 1: Fill in Your .env File

In Notepad, you should see something like this. Fill in the **REQUIRED** fields:

```env
# Google Cloud (REQUIRED)
GOOGLE_CLOUD_PROJECT=your-project-id
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# Gemini API (REQUIRED)
GEMINI_API_KEY=your-gemini-api-key

# MongoDB (OPTIONAL - leave empty if using Pinecone)
MONGODB_URI=
MONGODB_DB_NAME=failure_copilot

# Pinecone (RECOMMENDED - for chat/RAG)
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# BigQuery (OPTIONAL - leave empty to disable)
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses

# Frontend URL for CORS
FRONTEND_URL=http://localhost:3000
```

## 🔑 Step 2: Get Your API Keys

### Minimum Required (to get started):

1. **Gemini API Key** (REQUIRED)
   - Go to: https://makersuite.google.com/app/apikey
   - Sign in with Google
   - Click "Create API Key"
   - Copy the key → Paste in `.env` as `GEMINI_API_KEY=...`

2. **Google Cloud Project** (REQUIRED)
   - Go to: https://console.cloud.google.com/
   - Create a project (or use existing)
   - Copy Project ID → Paste in `.env` as `GOOGLE_CLOUD_PROJECT=...`

3. **Cloud Storage Bucket** (REQUIRED)
   - In Google Cloud Console → Cloud Storage
   - Create bucket named: `ai-failure-copilot-uploads`
   - Use this name in `.env` as `GCS_BUCKET_NAME=ai-failure-copilot-uploads`

### Recommended (for full functionality):

4. **Pinecone API Key** (for chat/RAG)
   - Go to: https://www.pinecone.io/
   - Sign up (free tier available)
   - Get API key from dashboard
   - Create index: `failure-logs` (384 dimensions, cosine)
   - Add to `.env`

## 💾 Step 3: Save the .env File

1. In Notepad, fill in your API keys
2. Click **File → Save** (or Ctrl+S)
3. Close Notepad

## 🚀 Step 4: Run the Backend Server

Open PowerShell in the backend folder and run:

```powershell
# Make sure you're in the backend folder
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# Activate virtual environment (if not already activated)
venv\Scripts\activate

# Run the server
py -m uvicorn main:app --reload --port 8080
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080
INFO:     Application startup complete.
```

## ✅ Step 5: Test It Works

### Test 1: Health Check
Open browser: `http://localhost:8080/health`

**Expected:** `{"status": "healthy", "service": "ai-failure-copilot-backend"}`

### Test 2: API Documentation
Open browser: `http://localhost:8080/docs`

**Expected:** Swagger UI with all endpoints

### Test 3: Upload Test
Create a file `test.log`:
```
2024-01-01 ERROR Test error
2024-01-01 INFO Test info
```

Then in PowerShell:
```powershell
curl -X POST http://localhost:8080/api/upload -F "file=@test.log"
```

## 📋 Quick Checklist

- [ ] Filled in `GEMINI_API_KEY` in `.env`
- [ ] Filled in `GOOGLE_CLOUD_PROJECT` in `.env`
- [ ] Filled in `GCS_BUCKET_NAME` in `.env`
- [ ] Saved `.env` file
- [ ] Created virtual environment (`py -m venv venv`)
- [ ] Activated virtual environment (`venv\Scripts\activate`)
- [ ] Installed dependencies (`pip install -r requirements.txt`)
- [ ] Started server (`py -m uvicorn main:app --reload --port 8080`)
- [ ] Tested health endpoint
- [ ] Tested upload endpoint

## 🆘 If You Get Errors

### "GEMINI_API_KEY is not set"
→ Make sure you saved the `.env` file with the key

### "GOOGLE_CLOUD_PROJECT is required"
→ Add your Google Cloud Project ID to `.env`

### "Cloud Storage upload failed"
→ Make sure:
- Bucket exists in Google Cloud
- Bucket name matches in `.env`
- Service account has permissions

### "Module not found"
→ Run: `pip install -r requirements.txt`

## 🎯 Priority Order

**Do this first (minimum to run):**
1. ✅ Get Gemini API key → Add to `.env`
2. ✅ Get Google Cloud Project ID → Add to `.env`
3. ✅ Create Cloud Storage bucket → Add name to `.env`
4. ✅ Save `.env` file
5. ✅ Run server
6. ✅ Test health endpoint

**Then add (for full features):**
7. ⚠️ Get Pinecone API key → Add to `.env` (for chat/RAG)

## 🎉 Success!

Once you see the server running and health check works, you're ready! 

**Next:** Connect your frontend to the backend (see frontend setup guide)

