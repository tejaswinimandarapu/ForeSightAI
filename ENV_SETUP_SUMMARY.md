# 📋 Environment Variables Setup Summary

## 🎯 Quick Answer

**You only need to add credentials in ONE place: `backend/.env`**

## 📂 File Structure

```
project 1/
├── backend/
│   ├── .env                    ← ⭐ ADD ALL CREDENTIALS HERE
│   └── env.example             ← Template (copy this to create .env)
│
└── ai-failure-copilot/         ← Frontend (NO .env needed for GCS)
    └── (no .env file needed)
```

## ✅ What You Need to Do

### Step 1: Create `backend/.env` file

**Location:** `C:\Users\tejas\OneDrive\Desktop\project 1\backend\.env`

**How to create:**
1. Open File Explorer
2. Navigate to: `C:\Users\tejas\OneDrive\Desktop\project 1\backend`
3. Copy `env.example` and rename it to `.env`
4. Or create a new text file named `.env` (make sure it's not `.env.txt`)

### Step 2: Add Required Variables

Open `backend/.env` and add these **REQUIRED** variables:

```env
# ============================================
# REQUIRED - Google Cloud Storage
# ============================================
GOOGLE_CLOUD_PROJECT=your-project-id-here
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# Choose ONE authentication method:
# Option A: Service Account Key File (Recommended)
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json

# Option B: Leave empty if using: gcloud auth application-default login
# GOOGLE_APPLICATION_CREDENTIALS=

# ============================================
# REQUIRED - Gemini API
# ============================================
GEMINI_API_KEY=your-gemini-api-key-here

# ============================================
# RECOMMENDED - Pinecone (for chat/RAG)
# ============================================
PINECONE_API_KEY=your-pinecone-api-key-here
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# ============================================
# OPTIONAL - MongoDB (only if not using Pinecone)
# ============================================
MONGODB_URI=
MONGODB_DB_NAME=failure_copilot

# ============================================
# OPTIONAL - BigQuery (for analytics only)
# ============================================
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses

# ============================================
# Frontend URL (usually don't need to change)
# ============================================
FRONTEND_URL=http://localhost:3000
```

## 🔑 Where to Get Each Value

### 1. GOOGLE_CLOUD_PROJECT
- Go to: https://console.cloud.google.com/
- Create or select a project
- Copy the **Project ID** (not Project Name)

### 2. GCS_BUCKET_NAME
- In Google Cloud Console → Cloud Storage
- Create a bucket named: `ai-failure-copilot-uploads`
- Use that exact name

### 3. GOOGLE_APPLICATION_CREDENTIALS
**Option A: Service Account Key (Recommended)**
1. Google Cloud Console → IAM & Admin → Service Accounts
2. Create Service Account → Grant "Storage Object Creator" role
3. Create Key → JSON → Download
4. Save JSON file (e.g., `gcs-credentials.json`) in `backend` folder
5. Add full path to `.env`

**Option B: Application Default Credentials**
```powershell
gcloud auth application-default login
```
Then leave `GOOGLE_APPLICATION_CREDENTIALS=` empty in `.env`

### 4. GEMINI_API_KEY
- Go to: https://makersuite.google.com/app/apikey
- Sign in → Create API Key → Copy

### 5. PINECONE_API_KEY
- Go to: https://www.pinecone.io/
- Sign up → Dashboard → API Keys → Copy
- Create index: `failure-logs` (384 dimensions, cosine)

## 📝 Complete Example `.env` File

Here's what a complete `backend/.env` file looks like:

```env
# Google Cloud (REQUIRED)
GOOGLE_CLOUD_PROJECT=my-awesome-project-12345
GCS_BUCKET_NAME=ai-failure-copilot-uploads
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json

# Gemini API (REQUIRED)
GEMINI_API_KEY=AIzaSyAbCdEfGhIjKlMnOpQrStUvWxYz1234567

# Pinecone (RECOMMENDED)
PINECONE_API_KEY=12345678-1234-1234-1234-123456789abc
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# MongoDB (OPTIONAL - leave empty if using Pinecone)
MONGODB_URI=
MONGODB_DB_NAME=failure_copilot

# BigQuery (OPTIONAL - leave empty to disable)
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses

# Frontend URL
FRONTEND_URL=http://localhost:3000
```

## ✅ Verification Checklist

After setting up `.env`, verify:

- [ ] `backend/.env` file exists
- [ ] `GOOGLE_CLOUD_PROJECT` is set (your actual project ID)
- [ ] `GCS_BUCKET_NAME` is set
- [ ] `GOOGLE_APPLICATION_CREDENTIALS` points to a valid JSON file (or is empty if using ADC)
- [ ] `GEMINI_API_KEY` is set
- [ ] `PINECONE_API_KEY` is set (if using chat/RAG features)
- [ ] All paths use correct Windows format

## 🚨 Common Mistakes

❌ **Wrong location:** Adding to root folder instead of `backend/` folder  
❌ **Wrong file name:** Using `.env.txt` instead of `.env`  
❌ **Wrong path format:** Using Linux paths (`/path/to/file`) instead of Windows paths  
❌ **Missing quotes:** Don't add quotes around values in `.env`  
❌ **Adding to PowerShell:** Don't run as command, add to `.env` file

## 📚 Related Documentation

- `backend/WHERE_TO_ADD_CREDENTIALS.md` - Detailed location guide
- `backend/SETUP_GCS_CREDENTIALS.md` - How to get GCS credentials
- `backend/GET_API_KEYS.md` - How to get all API keys
- `backend/env.example` - Template file

## 🆘 Need Help?

1. Check `backend/WHERE_TO_ADD_CREDENTIALS.md` for exact location
2. Check `backend/SETUP_GCS_CREDENTIALS.md` for credential setup
3. Make sure `.env` is in `backend` folder (not root)
4. Verify all paths are correct Windows paths

