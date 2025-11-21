# ✅ Quick Checklist - What to Do Right Now

## 📝 In Notepad (.env file):

Fill in these **REQUIRED** fields:

```env
GEMINI_API_KEY=paste-your-key-here
GOOGLE_CLOUD_PROJECT=paste-your-project-id-here
GCS_BUCKET_NAME=ai-failure-copilot-uploads
```

**Then:** Save the file (Ctrl+S) and close Notepad.

## 🔑 Where to Get Keys:

1. **Gemini API Key:**
   - https://makersuite.google.com/app/apikey
   - Click "Create API Key"
   - Copy → Paste in `.env`

2. **Google Cloud Project:**
   - https://console.cloud.google.com/
   - Create/select project
   - Copy Project ID → Paste in `.env`

3. **Cloud Storage Bucket:**
   - In Google Cloud Console → Cloud Storage
   - Create bucket: `ai-failure-copilot-uploads`
   - Already set in `.env` (just make sure bucket exists)

## 🚀 After Saving .env:

Run in PowerShell:

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
venv\Scripts\activate
py -m uvicorn main:app --reload --port 8080
```

## ✅ Test:

Open browser: `http://localhost:8080/health`

Should see: `{"status": "healthy"}`

## 🎯 That's It!

If health check works, everything is fine! 🎉

