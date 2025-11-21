# 🧹 Clean Start - Fix Lock File Issue

## 🔧 Quick Fix (Copy-Paste All)

Run these commands in PowerShell:

```powershell
# Navigate to frontend folder
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"

# Kill any Node processes
Get-Process | Where-Object {$_.ProcessName -like "*node*"} | Stop-Process -Force

# Delete lock file and cache
Remove-Item -Recurse -Force .next -ErrorAction SilentlyContinue

# Run frontend
npm run dev
```

## ✅ Expected Result

You should see:
```
  ▲ Next.js 16.0.3
  - Local:        http://localhost:3001
  - Ready in X seconds
```

## 🎯 Then Open Browser

Open: `http://localhost:3001`

**Port 3001 is fine!** The backend CORS already allows it.

## 📝 Note About Port 3001

- ✅ Port 3001 works perfectly
- ✅ Backend CORS allows it
- ✅ No need to change anything
- ✅ Just use `http://localhost:3001`

## 🎉 That's It!

Your frontend will be running on port 3001, which is perfectly fine!

