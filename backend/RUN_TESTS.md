# 🧪 Complete Testing Guide

## Prerequisites

1. ✅ Backend server running on `http://localhost:8080`
2. ✅ At least `GEMINI_API_KEY` set in `.env`
3. ✅ Optional: `PINECONE_API_KEY` for chat/embed tests

## Test Scripts

### Option 1: Using curl (Command Line)

#### Test 1: Health Check
```bash
curl http://localhost:8080/health
```

**Expected:**
```json
{"status":"healthy","service":"ai-failure-copilot-backend"}
```

#### Test 2: Upload File
```bash
# Create test file
echo "2024-01-01 ERROR Test error" > test.log
echo "2024-01-01 INFO Test info" >> test.log

# Upload
curl -X POST http://localhost:8080/api/upload \
  -F "file=@test.log"
```

**Expected:** JSON with `file_id`, `chunks`, `parsed_data`

#### Test 3: Analyze
```bash
curl -X POST http://localhost:8080/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "file_id": "test-123",
    "chunks": ["Error occurred", "System recovered"]
  }'
```

**Note:** Requires `GEMINI_API_KEY`

#### Test 4: Chat
```bash
curl -X POST http://localhost:8080/api/chat \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What happened?",
    "file_id": "test-123"
  }'
```

**Note:** Requires `PINECONE_API_KEY`

### Option 2: Using Python Script

Create `test_api.py`:

```python
import requests
import json

BASE_URL = "http://localhost:8080"

def test_health():
    """Test health endpoint"""
    response = requests.get(f"{BASE_URL}/health")
    print(f"✅ Health Check: {response.status_code}")
    print(f"   Response: {response.json()}\n")
    return response.status_code == 200

def test_upload():
    """Test file upload"""
    # Create test file
    with open("test.log", "w") as f:
        f.write("2024-01-01 ERROR Test error\n")
        f.write("2024-01-01 INFO Test info\n")
    
    # Upload
    with open("test.log", "rb") as f:
        files = {"file": ("test.log", f, "text/plain")}
        response = requests.post(f"{BASE_URL}/api/upload", files=files)
        print(f"✅ Upload: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   File ID: {data.get('file_id')}")
            print(f"   Chunks: {len(data.get('chunks', []))}\n")
            return data.get('file_id')
        else:
            print(f"   Error: {response.text}\n")
            return None

def test_analyze(file_id):
    """Test analysis endpoint"""
    data = {
        "file_id": file_id or "test-123",
        "chunks": ["Test chunk 1", "Test chunk 2"]
    }
    response = requests.post(f"{BASE_URL}/api/analyze", json=data)
    print(f"✅ Analyze: {response.status_code}")
    if response.status_code == 200:
        print(f"   Analysis completed\n")
    else:
        print(f"   Error: {response.text}\n")

def test_predict(file_id):
    """Test prediction endpoint"""
    data = {
        "file_id": file_id or "test-123"
    }
    response = requests.post(f"{BASE_URL}/api/predict", json=data)
    print(f"✅ Predict: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Risk Score: {data.get('risk_score')}\n")
    else:
        print(f"   Error: {response.text}\n")

if __name__ == "__main__":
    print("🧪 Testing Backend API\n")
    print("=" * 50 + "\n")
    
    # Run tests
    test_health()
    file_id = test_upload()
    
    if file_id:
        test_analyze(file_id)
        test_predict(file_id)
    
    print("=" * 50)
    print("✅ Testing complete!")
```

Run:
```bash
pip install requests
python test_api.py
```

### Option 3: Using Swagger UI (Easiest!)

1. Start server: `uvicorn main:app --reload --port 8080`
2. Open browser: `http://localhost:8080/docs`
3. Click "Try it out" on any endpoint
4. Fill in parameters
5. Click "Execute"

## Expected Results

### ✅ Success Indicators

1. **Health Check:**
   - Status: 200
   - Response: `{"status": "healthy"}`

2. **Upload:**
   - Status: 200
   - Has `file_id`, `chunks`, `parsed_data`
   - Chunks array is not empty

3. **Analyze:**
   - Status: 200
   - Has `analyses` object with 4 analysis types
   - Has `synthesis` field

4. **Predict:**
   - Status: 200
   - Has `risk_score` (0-100)
   - Has `time_to_failure`

### ⚠️ Expected Warnings (OK)

- "Cloud Storage upload failed" - OK, it's optional
- "BigQuery write error" - OK, it's optional
- "Pinecone service not available" - OK if not configured

## Common Issues

### Issue: "GEMINI_API_KEY is not set"
**Fix:** Add to `.env` file

### Issue: "Connection refused"
**Fix:** Make sure server is running on port 8080

### Issue: "Module 'requests' not found"
**Fix:** `pip install requests`

### Issue: Upload returns 500 error
**Check:**
- File is valid
- Server logs for error details
- `.env` file has required keys

## Performance Testing

### Load Test (Optional)

```python
import requests
import concurrent.futures

def test_endpoint(url):
    try:
        response = requests.get(url, timeout=5)
        return response.status_code
    except:
        return None

# Test 10 concurrent requests
url = "http://localhost:8080/health"
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
    results = list(executor.map(test_endpoint, [url] * 10))

print(f"Success rate: {sum(1 for r in results if r == 200) / len(results) * 100}%")
```

## ✅ Test Checklist

- [ ] Health endpoint works
- [ ] Upload endpoint accepts files
- [ ] Analyze endpoint processes requests
- [ ] Predict endpoint returns risk scores
- [ ] Chat endpoint works (if Pinecone configured)
- [ ] Embed endpoint works (if Pinecone configured)
- [ ] No critical errors in server logs
- [ ] Swagger UI loads correctly

## 🎉 Success!

If all tests pass, your backend is working correctly! 🚀

