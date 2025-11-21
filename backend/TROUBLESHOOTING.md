# 🔧 Troubleshooting - Server Not Starting

## ⚠️ Important: Run Commands in PowerShell, NOT Notepad!

**Notepad is for editing `.env` file only!**

Commands must be run in **PowerShell** (terminal/command prompt).

## 🚀 Step-by-Step Fix

### Step 1: Open PowerShell

1. Press `Windows Key + X`
2. Select **"Windows PowerShell"** or **"Terminal"**
3. Navigate to backend folder:
```powershell
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
```

### Step 2: Check Virtual Environment Exists

```powershell
# Check if venv folder exists
dir venv
```

**If it doesn't exist, create it:**
```powershell
py -m venv venv
```

### Step 3: Activate Virtual Environment

```powershell
venv\Scripts\activate
```

**You should see `(venv)` at the start of your prompt:**
```
(venv) PS C:\Users\tejas\...\backend>
```

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

**Wait for installation to complete** (may take 2-3 minutes)

### Step 5: Check .env File Exists

```powershell
# Check if .env file exists
Test-Path .env
```

**If it doesn't exist:**
```powershell
Copy-Item env.example .env
```

### Step 6: Run the Server

```powershell
py -m uvicorn main:app --reload --port 8080
```

## ✅ Expected Output

You should see:
```
INFO:     Will watch for changes in these directories: ['C:\\Users\\tejas\\...\\backend']
INFO:     Uvicorn running on http://127.0.0.1:8080 (Press CTRL+C to quit)
INFO:     Started reloader process [xxxxx] using WatchFiles
INFO:     Started server process [xxxxx]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## ❌ Common Issues & Fixes

### Issue 1: "No module named 'uvicorn'"

**Fix:**
```powershell
# Make sure virtual environment is activated
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Issue 2: "No module named 'fastapi'"

**Fix:**
```powershell
pip install -r requirements.txt
```

### Issue 3: "Cannot find main.py"

**Fix:**
```powershell
# Make sure you're in the backend folder
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# Check main.py exists
dir main.py
```

### Issue 4: "Port 8080 already in use"

**Fix:**
```powershell
# Use a different port
py -m uvicorn main:app --reload --port 8081
```

### Issue 5: Command runs but nothing happens

**Possible causes:**
- Virtual environment not activated
- Dependencies not installed
- Wrong directory

**Fix:**
```powershell
# 1. Navigate to backend
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# 2. Activate venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run server
py -m uvicorn main:app --reload --port 8080
```

### Issue 6: Error about .env file

**Fix:**
```powershell
# Make sure .env file exists
Copy-Item env.example .env

# Edit it with your API keys
notepad .env
```

## 📋 Complete Setup Script (Copy-Paste All)

```powershell
# Navigate to backend
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"

# Create virtual environment (if not exists)
if (-not (Test-Path venv)) {
    py -m venv venv
}

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (if not exists)
if (-not (Test-Path .env)) {
    Copy-Item env.example .env
}

# Run server
py -m uvicorn main:app --reload --port 8080
```

## 🎯 Quick Check

Run these commands one by one and tell me which one fails:

```powershell
# 1. Check you're in right folder
pwd

# 2. Check main.py exists
Test-Path main.py

# 3. Check venv exists
Test-Path venv

# 4. Activate venv
venv\Scripts\activate

# 5. Check uvicorn installed
pip show uvicorn

# 6. Run server
py -m uvicorn main:app --reload --port 8080
```

## 💡 Remember

- ✅ **PowerShell** = Run commands
- ✅ **Notepad** = Edit `.env` file only
- ✅ **Virtual environment** = Must be activated first
- ✅ **Dependencies** = Must be installed

## 🆘 Still Not Working?

Share the **exact error message** you see in PowerShell, and I'll help fix it!

