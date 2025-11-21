# 🚀 Quick Start Commands (PowerShell)

## ⚠️ Important: Use Correct Directory!

- **Backend** (Python) → `backend` folder
- **Frontend** (Node.js) → `ai-failure-copilot` folder

## 📦 Backend Setup & Run

### Step 1: Navigate to Backend
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
```

### Step 2: Activate Virtual Environment
```powershell
.\venv\Scripts\Activate.ps1
```

**OR** (if the above doesn't work):
```powershell
venv\Scripts\activate
```

**OR** (if you get execution policy error):
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\venv\Scripts\Activate.ps1
```

### Step 3: Run Backend Server
```powershell
uvicorn main:app --reload --port 8080
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080
```

## 🎨 Frontend Setup & Run

### Step 1: Navigate to Frontend
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
```

### Step 2: Install Dependencies (if not already done)
```powershell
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
```

## 🔧 Troubleshooting

### Issue: "venv module could not be loaded"
**Solution:** You're in the wrong folder! Make sure you're in the `backend` folder:
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
.\venv\Scripts\Activate.ps1
```

### Issue: "Execution Policy Error"
**Solution:** Run this first:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: "venv\Scripts\activate not found"
**Solution:** Use the full path with `.ps1`:
```powershell
.\venv\Scripts\Activate.ps1
```

## ✅ Quick Test

### Test Backend (in new PowerShell window)
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8080
```

### Test Frontend (in another PowerShell window)
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
npm run dev
```

## 📝 Complete Workflow

**Terminal 1 (Backend):**
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
.\venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8080
```

**Terminal 2 (Frontend):**
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\ai-failure-copilot"
npm run dev
```

Then open: http://localhost:3000

