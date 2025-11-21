# 🔧 Fix Port 8080 Error (WinError 10013)

## ❌ The Problem

You're getting:
```
ERROR: [WinError 10013] An attempt was made to access a socket in a way forbidden by its access permissions
```

This means **port 8080 is already in use** or blocked.

## ✅ Solution 1: Use a Different Port (Easiest)

Just use port 8081 instead:

```powershell
uvicorn main:app --reload --port 8081
```

**Then update frontend** to use port 8081:
1. Open `ai-failure-copilot/src/lib/api-config.ts`
2. Change: `API_BASE_URL = "http://localhost:8081"`

## ✅ Solution 2: Find and Kill Process Using Port 8080

### Step 1: Find what's using port 8080
```powershell
netstat -ano | findstr :8080
```

This will show something like:
```
TCP    0.0.0.0:8080           0.0.0.0:0              LISTENING       12345
```

The last number (12345) is the Process ID (PID).

### Step 2: Kill the process
```powershell
taskkill /PID 12345 /F
```

Replace `12345` with the actual PID from step 1.

### Step 3: Try again
```powershell
uvicorn main:app --reload --port 8080
```

## ✅ Solution 3: Use Port 8000 (Default)

Uvicorn's default port is 8000:

```powershell
uvicorn main:app --reload
```

This will use port 8000 automatically.

**Then update frontend:**
- Change `api-config.ts` to: `API_BASE_URL = "http://localhost:8000"`

## 🎯 Recommended: Use Port 8081

**Backend:**
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8081
```

**Frontend (update api-config.ts):**
```typescript
export const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8081";
```

## 🔍 Check All Ports in Use

To see all listening ports:
```powershell
netstat -ano | findstr LISTENING
```

## ✅ Quick Fix Command

Just run this instead:
```powershell
uvicorn main:app --reload --port 8081
```

