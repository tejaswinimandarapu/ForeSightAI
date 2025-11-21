# 📍 Where to Add Google Cloud Credentials

## ✅ Summary

You need to add `GOOGLE_APPLICATION_CREDENTIALS` in **ONE place only**: the `backend/.env` file.

## 📂 File Location

```
project 1/
└── backend/
    ├── .env                    ← ADD CREDENTIALS HERE
    └── env.example             ← Template file (copy this to create .env)
```

## 🔧 Step-by-Step Instructions

### Step 1: Check if `.env` file exists

**Location:** `C:\Users\tejas\OneDrive\Desktop\project 1\backend\.env`

If it doesn't exist:
1. Copy `env.example` to `.env`
2. Or create a new file named `.env` in the `backend` folder

### Step 2: Open the `.env` file

You can use:
- Notepad
- VS Code
- Any text editor

### Step 3: Add the credentials line

Add this line in your `backend/.env` file:

```env
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json
```

**Important:** Replace the path with the actual location where you saved your service account JSON key file.

### Step 4: Complete `.env` file example

Your `backend/.env` file should look like this:

```env
# Google Cloud (REQUIRED)
GOOGLE_CLOUD_PROJECT=your-project-id
GCS_BUCKET_NAME=ai-failure-copilot-uploads

# Google Cloud Storage Authentication
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json

# Gemini API (REQUIRED)
GEMINI_API_KEY=your-gemini-api-key

# Pinecone (RECOMMENDED)
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# MongoDB (OPTIONAL)
MONGODB_URI=
MONGODB_DB_NAME=failure_copilot

# BigQuery (OPTIONAL)
BIGQUERY_DATASET=
BIGQUERY_TABLE=analyses

# Frontend URL for CORS
FRONTEND_URL=http://localhost:3000
```

## 🚫 Where NOT to Add It

❌ **NOT in PowerShell** - Don't run it as a command  
❌ **NOT in frontend** - Frontend doesn't need this  
❌ **NOT in any other file** - Only in `backend/.env`

## 📝 Windows Path Format

When adding the path in `.env`, you can use:

**Option 1: Forward slashes (works in Python)**
```env
GOOGLE_APPLICATION_CREDENTIALS=C:/Users/tejas/OneDrive/Desktop/project 1/backend/gcs-credentials.json
```

**Option 2: Double backslashes**
```env
GOOGLE_APPLICATION_CREDENTIALS=C:\\Users\\tejas\\OneDrive\\Desktop\\project 1\\backend\\gcs-credentials.json
```

**Option 3: Single backslashes (may work, but Option 1 is safer)**
```env
GOOGLE_APPLICATION_CREDENTIALS=C:\Users\tejas\OneDrive\Desktop\project 1\backend\gcs-credentials.json
```

## 🔍 How to Verify

After adding to `.env`, test it:

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
python -c "from config import settings; print('GOOGLE_APPLICATION_CREDENTIALS:', settings.GOOGLE_APPLICATION_CREDENTIALS)"
```

Or just start your backend server - if credentials are wrong, you'll get a clear error message.

## 📚 Related Files

- `backend/env.example` - Template file (shows what should be in `.env`)
- `backend/SETUP_GCS_CREDENTIALS.md` - Detailed guide on getting credentials
- `backend/config.py` - Reads the `.env` file (you don't need to edit this)

## ✅ Checklist

- [ ] Created `backend/.env` file (copy from `env.example` if needed)
- [ ] Added `GOOGLE_CLOUD_PROJECT=your-project-id`
- [ ] Added `GCS_BUCKET_NAME=ai-failure-copilot-uploads`
- [ ] Added `GOOGLE_APPLICATION_CREDENTIALS=path/to/key.json` (with actual path)
- [ ] Saved the `.env` file
- [ ] Verified the service account JSON file exists at that path

## 🆘 Still Having Issues?

1. Make sure the `.env` file is in the `backend` folder (not root folder)
2. Make sure the path to the JSON file is correct
3. Make sure the JSON file actually exists at that location
4. Check `backend/SETUP_GCS_CREDENTIALS.md` for detailed setup instructions

