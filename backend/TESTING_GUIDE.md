# Backend Testing & Running Guide

## ✅ Issues Fixed

1. ✅ Fixed incomplete print statement in `pinecone_service.py`
2. ✅ Improved error handling in `rag.py` for optional services
3. ✅ Made Cloud Storage optional in upload endpoint
4. ✅ All imports verified and working

## 🚀 Quick Start

### Step 1: Install Dependencies

```bash
cd backend
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Mac/Linux:
source venv/bin/activate

pip install -r requirements.txt
```

### Step 2: Set Up Environment Variables

Create `.env` file in `backend/` folder:

```env
# Minimum Required
GEMINI_API_KEY=your-gemini-api-key
GOOGLE_CLOUD_PROJECT=your-project-id

# Optional but Recommended
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# Optional
GCS_BUCKET_NAME=ai-failure-copilot-uploads
BIGQUERY_DATASET=
MONGODB_URI=
```

### Step 3: Run the Server

```bash
uvicorn main:app --reload --port 8080
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080
INFO:     Application startup complete.
```

## 🧪 Testing Endpoints

### 1. Health Check

```bash
curl http://localhost:8080/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "service": "ai-failure-copilot-backend"
}
```

### 2. Root Endpoint

```bash
curl http://localhost:8080/
```

**Expected Response:**
```json
{
  "message": "ForeSight API",
  "status": "healthy"
}
```

### 3. Test Upload Endpoint

Create a test file `test.log`:
```
2024-01-01 10:00:00 ERROR Database connection failed
2024-01-01 10:05:00 WARNING High CPU usage detected
2024-01-01 10:10:00 INFO System recovered
```

Then test:
```bash
curl -X POST http://localhost:8080/api/upload \
  -F "file=@test.log"
```

**Expected Response:**
```json
{
  "file_id": "uuid-here",
  "filename": "test.log",
  "gcs_path": "uploads/...",
  "chunks": [...],
  "parsed_data": {...}
}
```

### 4. Test Analyze Endpoint

```bash
curl -X POST http://localhost:8080/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "test-file-id",
    "chunks": ["Error occurred at 10:00", "System recovered at 10:10"]
  }'
```

**Note:** Requires `GEMINI_API_KEY` to be set.

### 5. Test Chat Endpoint

```bash
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What errors occurred?",
    "file_id": "test-file-id"
  }'
```

**Note:** Requires `PINECONE_API_KEY` and embeddings to be set up.

### 6. Test Predict Endpoint

```bash
curl -X POST http://localhost:8080/api/predict \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "test-file-id"
  }'
```

## 📋 Complete Test Script

Create `test_backend.py`:

```python
import requests
import json

BASE_URL = "http://localhost:8080"

def test_health():
    response = requests.get(f"{BASE_URL}/health")
    print("Health Check:", response.json())
    assert response.status_code == 200

def test_upload():
    with open("test.log", "w") as f:
        f.write("2024-01-01 ERROR Test error\n2024-01-01 INFO Test info")
    
    with open("test.log", "rb") as f:
        files = {"file": ("test.log", f, "text/plain")}
        response = requests.post(f"{BASE_URL}/api/upload", files=files)
        print("Upload:", response.json())
        return response.json().get("file_id")

def test_analyze(file_id):
    data = {
        "file_id": file_id,
        "chunks": ["Test chunk 1", "Test chunk 2"]
    }
    response = requests.post(f"{BASE_URL}/api/analyze", json=data)
    print("Analyze:", response.json())

if __name__ == "__main__":
    test_health()
    file_id = test_upload()
    if file_id:
        test_analyze(file_id)
```

Run:
```bash
python test_backend.py
```

## 🔍 Troubleshooting

### Issue: "GEMINI_API_KEY is not set"
**Solution:** Add `GEMINI_API_KEY` to `.env` file

### Issue: "Cloud Storage upload failed"
**Solution:** This is OK - Cloud Storage is optional. The upload will still work locally.

### Issue: "Pinecone service not available"
**Solution:** Either add `PINECONE_API_KEY` to `.env` or skip chat/embed endpoints

### Issue: Import errors
**Solution:** Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Issue: Port already in use
**Solution:** Use a different port:
```bash
uvicorn main:app --reload --port 8081
```

## ✅ Verification Checklist

- [ ] Server starts without errors
- [ ] `/health` endpoint returns 200
- [ ] `/api/upload` works (even without Cloud Storage)
- [ ] `/api/analyze` works (requires Gemini API key)
- [ ] All optional services fail gracefully

## 🎯 Expected Behavior

### With All Services Configured:
- ✅ All endpoints work
- ✅ Files uploaded to Cloud Storage
- ✅ Analytics written to BigQuery
- ✅ Embeddings stored in Pinecone

### With Minimal Configuration (Gemini only):
- ✅ Upload works (local storage)
- ✅ Analyze works (Gemini)
- ✅ Predict works (Gemini)
- ⚠️ Chat/Embed won't work (need Pinecone)

### Without Any Services:
- ✅ Health check works
- ✅ Server starts
- ❌ Most endpoints will fail (need at least Gemini)

## 📊 API Documentation

Once server is running, visit:
- **Swagger UI**: http://localhost:8080/docs
- **ReDoc**: http://localhost:8080/redoc

## 🎉 Success Criteria

Your backend is working correctly if:
1. ✅ Server starts without errors
2. ✅ Health endpoint returns 200
3. ✅ Upload endpoint accepts files
4. ✅ Analyze endpoint processes requests (with Gemini key)
5. ✅ No import errors in logs

## 🚀 Next Steps

1. Test all endpoints
2. Set up frontend to connect to backend
3. Deploy to Cloud Run (see `DEPLOYMENT.md`)

