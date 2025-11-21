# ⚡ Quick Fix - Server Not Starting

## 🎯 The Problem

You're not seeing the server output. This usually means:
1. Virtual environment not activated
2. Dependencies not installed
3. Running command in wrong place

## ✅ Quick Fix (Copy-Paste All)

Open **PowerShell** (NOT Notepad) and run:

```powershell
# Step 1: Go to backend folder
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# Step 2: Create venv (if needed)
py -m venv venv

# Step 3: Activate venv
venv\Scripts\activate

# Step 4: Install everything
pip install -r requirements.txt

# Step 5: Run server
py -m uvicorn main:app --reload --port 8080
```

## 📍 Where to Run Commands

- ❌ **NOT in Notepad** - Notepad is only for editing `.env` file
- ✅ **YES in PowerShell** - This is where you run commands

## 🔍 What You Should See

After running the last command, you should see:

```
INFO:     Will watch for changes...
INFO:     Uvicorn running on http://127.0.0.1:8080
INFO:     Started reloader process...
INFO:     Started server process...
INFO:     Application startup complete.
```

## ⚠️ If You See Errors

**"No module named 'uvicorn'"**
→ Run: `pip install -r requirements.txt`

**"Cannot find main.py"**
→ Make sure you're in the backend folder

**"Port already in use"**
→ Use: `--port 8081` instead

## 🎯 Test It Works

Once you see "Application startup complete", open browser:
- `http://localhost:8080/health`

Should show: `{"status": "healthy"}`

## 💡 Remember

- **PowerShell** = Run commands ✅
- **Notepad** = Edit files only ✅

