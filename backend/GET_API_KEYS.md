# How to Get All API Keys & Credentials

## 🔑 Quick Reference for `.env` File

### 1. Pinecone (Lines 12-15) ⭐ EASIEST

**Steps:**
1. Go to https://www.pinecone.io/
2. Sign up (free)
3. Dashboard → **"API Keys"** → Copy your key
4. Dashboard → **"Indexes"** → Create index named `failure-logs`
   - Dimensions: `384`
   - Metric: `cosine`
   - Region: `us-east-1`

**Add to `.env`:**
```env
PINECONE_API_KEY=your-key-here
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1
```

---

### 2. Google Gemini API (Line 6)

**Steps:**
1. Go to https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click **"Create API Key"**
4. Copy the key

**Add to `.env`:**
```env
GEMINI_API_KEY=your-gemini-key-here
```

---

### 3. Google Cloud Project (Line 2)

**Steps:**
1. Go to https://console.cloud.google.com/
2. Create a new project (or use existing)
3. Note the **Project ID** (not Project Name)

**Add to `.env`:**
```env
GOOGLE_CLOUD_PROJECT=your-project-id
```

---

### 4. Cloud Storage Bucket (Line 3)

**Steps:**
1. In Google Cloud Console → **Cloud Storage**
2. Click **"Create Bucket"**
3. Name it: `ai-failure-copilot-uploads`
4. Choose region: `us-central1`
5. Click **"Create"**

**Add to `.env`:**
```env
GCS_BUCKET_NAME=ai-failure-copilot-uploads
```

---

### 5. BigQuery (Lines 17-18) - OPTIONAL ⚠️

**Only needed if you want analytics/metrics tracking**

**Steps:**
1. In Google Cloud Console → **BigQuery**
2. Click **"Create Dataset"**
3. Dataset ID: `failure_metrics`
4. Location: `US`
5. Click **"Create Dataset"**

**Add to `.env` (or leave empty to disable):**
```env
BIGQUERY_DATASET=failure_metrics
BIGQUERY_TABLE=analyses
```

**Recommendation:** Skip this for now - it's only for analytics, not core functionality!

---

### 6. MongoDB (Lines 8-9) - OPTIONAL ⚠️

**Only if you want MongoDB instead of Pinecone:**

**Option A: MongoDB Atlas (Cloud - Free Tier)**
1. Go to https://www.mongodb.com/cloud/atlas
2. Sign up (free tier available)
3. Create cluster → Get connection string

**Option B: Local MongoDB**
```env
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB_NAME=failure_copilot
```

**Recommendation:** Skip MongoDB, use Pinecone instead!

---

## 📝 Complete `.env` Template

```env
# Google Cloud
GOOGLE_CLOUD_PROJECT=your-project-id-here
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# Gemini API
GEMINI_API_KEY=your-gemini-api-key-here

# MongoDB (OPTIONAL - leave empty if using Pinecone)
MONGODB_URI=
MONGODB_DB_NAME=failure_copilot

# Pinecone (RECOMMENDED)
PINECONE_API_KEY=your-pinecone-api-key-here
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# BigQuery (OPTIONAL - for analytics only, leave empty to disable)
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses

# Frontend URL for CORS
FRONTEND_URL=http://localhost:3000
```

---

## 🎯 Priority Order

**Minimum to get started:**
1. ✅ **Gemini API Key** (required for AI analysis)
2. ✅ **Pinecone API Key** (required for chat/RAG)
3. ✅ **Google Cloud Project** (required for storage)

**Can add later:**
4. ⚠️ Cloud Storage Bucket (auto-created if needed)

**Optional (for analytics only):**
5. ❌ BigQuery (not needed for core functionality)

**Optional:**
6. ❌ MongoDB (not needed if using Pinecone)
7. ❌ BigQuery (only for analytics, not core functionality)

---

## 🚀 Quick Start Checklist

- [ ] Get Gemini API key → https://makersuite.google.com/app/apikey
- [ ] Get Pinecone API key → https://www.pinecone.io/
- [ ] Create Google Cloud project → https://console.cloud.google.com/
- [ ] Update `.env` file with all keys
- [ ] Test backend: `uvicorn main:app --reload`

---

## 💡 Tips

1. **Start with free tiers** - All services offer free tiers for development
2. **Use Pinecone over MongoDB** - Easier setup, better for vector search
3. **Auto-creation** - Cloud Storage and BigQuery will auto-create if missing
4. **Test incrementally** - Add one service at a time and test

Need help with any specific service? Check the individual setup guides!

