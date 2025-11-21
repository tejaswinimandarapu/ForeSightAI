# 🔧 Fix Frontend Error - Lock File Issue

## ❌ The Problem

1. **Port 3000 is in use** - Another process is using it
2. **Lock file error** - Another Next.js instance might be running
3. **Multiple lockfiles warning** - There's a lockfile in parent directory

## ✅ Quick Fix

### Step 1: Kill Existing Next.js Processes

Run in PowerShell:

```powershell
# Find and kill Next.js processes
Get-Process | Where-Object {$_.ProcessName -like "*node*"} | Stop-Process -Force
```

Or manually:
- Press `CTRL+C` in any terminal running `npm run dev`
- Close any terminal windows that might have Next.js running

### Step 2: Delete Lock File

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"

# Delete the lock file
Remove-Item -Recurse -Force .next -ErrorAction SilentlyContinue
```

### Step 3: Update Backend CORS (for port 3001)

Since frontend is using port 3001, update backend `.env`:

In `backend/.env`, make sure:
```env
FRONTEND_URL=http://localhost:3001
```

Or the backend config already includes both ports, so it should work.

### Step 4: Run Frontend Again

```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
npm run dev
```

## ✅ Alternative: Use Port 3000

If you want to use port 3000:

### Step 1: Find what's using port 3000

```powershell
netstat -ano | findstr :3000
```

### Step 2: Kill that process

```powershell
# Replace PID with the number from step 1
taskkill /PID <PID> /F
```

### Step 3: Run frontend

```powershell
npm run dev
```

## 🎯 Recommended: Use Port 3001

Since Next.js automatically switched to 3001, just use that:

1. **Frontend:** `http://localhost:3001` ✅
2. **Backend:** `http://localhost:8080` ✅
3. **Update `.env.local`** (optional, but recommended):
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8080
   ```

The backend CORS already allows both ports, so it should work!

## ✅ After Fix

You should see:
```
  ▲ Next.js 16.0.3
  - Local:        http://localhost:3001
  - Ready in X seconds
```

Then open: `http://localhost:3001`

## 🎉 That's It!

Port 3001 is fine - just use that instead of 3000!

