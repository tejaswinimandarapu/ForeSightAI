# 🔧 Fix Pinecone Error - Step by Step

## ❌ The Problem

The old `pinecone-client` package is still installed. You need to remove it and install the new `pinecone` package.

## ✅ Fix (Copy-Paste These Commands)

Run these commands **one by one** in PowerShell:

```powershell
# 1. Make sure you're in backend folder and venv is activated
cd "C:\Users\tejas\OneDrive\Desktop\project 1\backend"
venv\Scripts\activate

# 2. Uninstall the OLD package
pip uninstall pinecone-client -y

# 3. Install the NEW package
pip install pinecone

# 4. Verify it's installed
pip show pinecone
```

## 🚀 Then Run Server

```powershell
py -m uvicorn main:app --port 8080
```

## ✅ Expected Output

After running the commands, you should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8080
INFO:     Application startup complete.
```

## 🆘 If Still Not Working

If you still get the error, try:

```powershell
# Remove all pinecone packages
pip uninstall pinecone pinecone-client -y

# Clear pip cache
pip cache purge

# Install fresh
pip install pinecone

# Verify
pip list | findstr pinecone
```

You should see only `pinecone` (not `pinecone-client`).

