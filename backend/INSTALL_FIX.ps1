# Quick Fix Script for Installation Issues
# Run this in PowerShell: .\INSTALL_FIX.ps1

Write-Host "🔧 Fixing Installation Issues..." -ForegroundColor Cyan

# Check if venv is activated
if (-not $env:VIRTUAL_ENV) {
    Write-Host "⚠️  Virtual environment not activated!" -ForegroundColor Yellow
    Write-Host "Activating venv..." -ForegroundColor Yellow
    & ".\venv\Scripts\Activate.ps1"
}

# Upgrade pip
Write-Host "`n📦 Upgrading pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip

# Upgrade build tools
Write-Host "`n🔨 Upgrading build tools..." -ForegroundColor Cyan
pip install --upgrade setuptools wheel

# Try installing with no cache
Write-Host "`n📥 Installing dependencies (no cache)..." -ForegroundColor Cyan
pip install -r requirements.txt --no-cache-dir

Write-Host "`n✅ Done! Try running the server now:" -ForegroundColor Green
Write-Host "   py -m uvicorn main:app --reload --port 8080" -ForegroundColor Yellow

