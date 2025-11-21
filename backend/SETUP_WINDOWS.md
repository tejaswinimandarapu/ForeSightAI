# Windows Setup Guide - Backend

## ✅ Python is Installed!

You have Python 3.14.0 installed. On Windows, use `py` instead of `python`.

## 🚀 Step-by-Step Setup (Windows)

### Step 1: Navigate to Backend Folder

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
```

### Step 2: Create Virtual Environment

**Use `py` instead of `python`:**

```powershell
py -m venv venv
```

### Step 3: Activate Virtual Environment

```powershell
venv\Scripts\activate
```

You should see `(venv)` at the start of your prompt.

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 5: Create .env File

```powershell
Copy-Item env.example .env
```

### Step 6: Edit .env File

Open `.env` in Notepad or VS Code and add your API keys:

```env
# REQUIRED
GEMINI_API_KEY=your-gemini-api-key
GOOGLE_CLOUD_PROJECT=your-project-id
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# RECOMMENDED
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1
```

### Step 7: Run the Server

```powershell
py -m uvicorn main:app --reload --port 8080
```

Or if `uvicorn` is in PATH:

```powershell
uvicorn main:app --reload --port 8080
```

## 📋 Complete Commands (Copy-Paste)

```powershell
# Navigate to backend
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# Create virtual environment
py -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy env file
Copy-Item env.example .env

# Edit .env file (add your API keys)
notepad .env

# Run server
py -m uvicorn main:app --reload --port 8080
```

## ✅ Verification

After running the server, you should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080
```

Then test:
- Open browser: `http://localhost:8080/health`
- Should see: `{"status": "healthy"}`

## 🔧 Troubleshooting

### "py is not recognized"
- Python might not be installed properly
- Try: `python3 --version` or `python3.14 --version`

### "pip is not recognized"
- Use: `py -m pip install -r requirements.txt`

### "uvicorn is not recognized"
- Use: `py -m uvicorn main:app --reload --port 8080`

## 💡 Key Difference on Windows

- ❌ Don't use: `python` (might not work)
- ✅ Use: `py` (Windows Python launcher)
- ✅ Or: `python3` (if available)

## 🎉 That's It!

Once you see the server running, you're all set! 🚀

