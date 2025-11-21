# 🚀 Frontend Quick Start

## ✅ Good News!

Your frontend is **already configured** to connect to the backend! Just need to:

1. Create `.env.local` file
2. Install dependencies
3. Run the frontend

## 📝 Step 1: Create `.env.local` File

In the `ai-failure-copilot` folder, create a file named `.env.local`:

**Content:**
```env
NEXT_PUBLIC_API_URL=http://localhost:8080
```

**How to create:**
- Open Notepad
- Paste the content above
- Save as: `.env.local` (make sure it's `.env.local` not `.env.local.txt`)
- Save it in: `C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot\`

## 📦 Step 2: Install Dependencies

Open PowerShell in the `ai-failure-copilot` folder:

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
npm install
```

Wait for installation to complete (2-3 minutes).

## 🚀 Step 3: Run Frontend

```powershell
npm run dev
```

You should see:
```
  ▲ Next.js 16.0.3
  - Local:        http://localhost:3000
  - Ready in X seconds
```

## ✅ Step 4: Test It!

1. **Open browser:** `http://localhost:3000`
2. **You should see:** The ForeSight UI
3. **Try uploading a file** or click "Run Sample Analysis"

## 🎯 What Should Happen

1. Frontend calls backend at `http://localhost:8080`
2. Backend processes the request
3. Results displayed in frontend

## 🔧 Troubleshooting

### "Module not found"
→ Run: `npm install`

### "Cannot connect to backend"
→ Make sure backend is running on port 8080

### "Port 3000 already in use"
→ Use: `npm run dev -- -p 3001`

## 📋 Complete Commands (Copy-Paste)

```powershell
# Navigate to frontend
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"

# Install dependencies
npm install

# Run frontend
npm run dev
```

## 🎉 Success!

Once you see:
- ✅ Backend running: `http://localhost:8080`
- ✅ Frontend running: `http://localhost:3000`
- ✅ Browser shows the UI

**You're all set!** 🚀

