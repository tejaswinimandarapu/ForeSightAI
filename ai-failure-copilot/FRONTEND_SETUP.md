# 🎨 Frontend Setup - Connect to Backend

## ✅ Current Status

Your frontend is already configured to use the FastAPI backend! Just need to set the API URL.

## 🚀 Quick Setup (3 Steps)

### Step 1: Create `.env.local` File

In the `ai-failure-copilot` folder, create a file named `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8080
```

**I've already created this file for you!** ✅

### Step 2: Install Frontend Dependencies

Open PowerShell in the `ai-failure-copilot` folder:

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
npm install
```

### Step 3: Run Frontend

```powershell
npm run dev
```

You should see:
```
  ▲ Next.js 16.0.3
  - Local:        http://localhost:3000
  - Ready in X seconds
```

## ✅ Verification

1. **Backend running:** `http://localhost:8080` ✅
2. **Frontend running:** `http://localhost:3000` ✅
3. **Open browser:** `http://localhost:3000`

## 🧪 Test the Connection

1. Open `http://localhost:3000` in browser
2. Try uploading a file
3. Check browser console (F12) for any errors
4. Check backend terminal for API requests

## 📋 What's Already Configured

✅ **API Configuration** (`src/lib/api-config.ts`)
- Points to `http://localhost:8080` by default
- Can be overridden with `.env.local`

✅ **API Service** (`src/lib/api-service.ts`)
- All endpoints configured
- Upload, Analyze, Embed, Chat, Predict

✅ **Frontend Updated** (`src/app/page.tsx`)
- Uses new API service
- Calls FastAPI backend

## 🔧 Troubleshooting

### "Cannot connect to backend"
- Make sure backend is running on port 8080
- Check `.env.local` has correct URL
- Restart frontend after changing `.env.local`

### "CORS error"
- Backend CORS is configured for `http://localhost:3000`
- Should work automatically

### "API request failed"
- Check backend is running
- Check API keys in backend `.env` file
- Check browser console for error details

## 🎯 Expected Flow

1. **User uploads file** → Frontend calls `/api/upload`
2. **Backend processes** → Stores in Cloud Storage, parses, chunks
3. **Frontend calls analyze** → `/api/analyze` with chunks
4. **Backend uses Gemini** → Returns analysis
5. **Frontend displays** → Shows results to user

## 🎉 That's It!

Once both servers are running:
- **Backend:** `http://localhost:8080` ✅
- **Frontend:** `http://localhost:3000` ✅

Your full-stack app is ready! 🚀

