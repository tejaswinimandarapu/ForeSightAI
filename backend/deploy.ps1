# ForeSight Backend - Cloud Run Deployment Script
# Run this script from the backend directory

param(
    [Parameter(Mandatory=$true)]
    [string]$ProjectId,
    
    [Parameter(Mandatory=$false)]
    [string]$Region = "us-central1",
    
    [Parameter(Mandatory=$false)]
    [string]$ServiceName = "foresight-backend"
)

Write-Host "🚀 Starting ForeSight Backend Deployment..." -ForegroundColor Green
Write-Host ""

# Check if gcloud is installed
$gcloudPath = $null
$possiblePaths = @(
    "C:\Program Files (x86)\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd",
    "C:\Program Files\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd",
    "$env:LOCALAPPDATA\Google\Cloud SDK\google-cloud-sdk\bin\gcloud.cmd"
)

# Try to find gcloud
foreach ($path in $possiblePaths) {
    if (Test-Path $path) {
        $gcloudPath = $path
        break
    }
}

# Also try checking PATH
if (-not $gcloudPath) {
    try {
        $gcloudCheck = Get-Command gcloud -ErrorAction Stop
        $gcloudPath = "gcloud"
    } catch {
        # gcloud not in PATH
    }
}

if (-not $gcloudPath) {
    Write-Host "❌ Google Cloud SDK not found. Please install it first:" -ForegroundColor Red
    Write-Host "   https://cloud.google.com/sdk/docs/install" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "If gcloud is installed, try:" -ForegroundColor Yellow
    Write-Host "   1. Close and reopen PowerShell" -ForegroundColor Yellow
    Write-Host "   2. Or add to PATH manually" -ForegroundColor Yellow
    exit 1
}

# Test gcloud
try {
    $gcloudVersion = & $gcloudPath --version 2>&1 | Select-Object -First 1
    Write-Host "✅ Google Cloud SDK found: $gcloudVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Google Cloud SDK found but not working. Please reinstall:" -ForegroundColor Red
    Write-Host "   https://cloud.google.com/sdk/docs/install" -ForegroundColor Yellow
    exit 1
}

# Set the project
Write-Host "📋 Setting GCP project to: $ProjectId" -ForegroundColor Cyan
& $gcloudPath config set project $ProjectId

# Enable required APIs
Write-Host ""
Write-Host "🔧 Enabling required Google Cloud APIs..." -ForegroundColor Cyan
& $gcloudPath services enable cloudbuild.googleapis.com
& $gcloudPath services enable run.googleapis.com
& $gcloudPath services enable storage.googleapis.com
& $gcloudPath services enable bigquery.googleapis.com
& $gcloudPath services enable artifactregistry.googleapis.com

# Build and submit image
Write-Host ""
Write-Host "🏗️  Building Docker image..." -ForegroundColor Cyan
$imageTag = "gcr.io/$ProjectId/$ServiceName"
& $gcloudPath builds submit --tag $imageTag

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host "✅ Build successful!" -ForegroundColor Green

# Deploy to Cloud Run
Write-Host ""
Write-Host "🚀 Deploying to Cloud Run..." -ForegroundColor Cyan
Write-Host "   Service: $ServiceName" -ForegroundColor Yellow
Write-Host "   Region: $Region" -ForegroundColor Yellow
Write-Host "   Image: $imageTag" -ForegroundColor Yellow
Write-Host ""

# Read environment variables from .env file if it exists
$envVars = @()
if (Test-Path ".env") {
    Write-Host "📝 Reading environment variables from .env file..." -ForegroundColor Cyan
    $envContent = Get-Content ".env"
    foreach ($line in $envContent) {
        if ($line -match '^([^#][^=]+)=(.*)$') {
            $key = $matches[1].Trim()
            $value = $matches[2].Trim()
            if ($value -and $value -ne '""' -and $value -ne "''") {
                $envVars += "$key=$value"
            }
        }
    }
    Write-Host "   Found $($envVars.Count) environment variables" -ForegroundColor Green
} else {
    Write-Host "⚠️  No .env file found. You will need to set environment variables manually." -ForegroundColor Yellow
}

# Build the deploy command
$deployArgs = @(
    "run", "deploy", $ServiceName,
    "--image", $imageTag,
    "--platform", "managed",
    "--region", $Region,
    "--allow-unauthenticated",
    "--memory", "2Gi",
    "--cpu", "2",
    "--timeout", "300",
    "--max-instances", "10"
)

if ($envVars.Count -gt 0) {
    $envVarsString = $envVars -join ","
    $deployArgs += "--set-env-vars"
    $deployArgs += $envVarsString
}

# Execute deployment
Write-Host "Running deployment command..." -ForegroundColor Cyan
& $gcloudPath $deployArgs

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✅ Deployment successful!" -ForegroundColor Green
    Write-Host ""
    
    # Get the service URL - try multiple methods
    $serviceUrl = $null
    
    # Method 1: Try with format value
    try {
        $urlOutput = & $gcloudPath run services describe $ServiceName --region $Region --format="value(status.url)" 2>&1
        if ($urlOutput -and $urlOutput -notmatch "error" -and $urlOutput -notmatch "not found") {
            $serviceUrl = $urlOutput.ToString().Trim()
        }
    } catch {
        # Continue to next method
    }
    
    # Method 2: Try with JSON format
    if (-not $serviceUrl) {
        try {
            $jsonOutput = & $gcloudPath run services describe $ServiceName --region $Region --format="json" 2>&1 | ConvertFrom-Json
            if ($jsonOutput.status.url) {
                $serviceUrl = $jsonOutput.status.url
            }
        } catch {
            # Continue to fallback
        }
    }
    
    # Method 3: Construct URL (fallback)
    if (-not $serviceUrl) {
        # Cloud Run URL format: https://SERVICE-REGION-PROJECT.a.run.app
        $serviceUrl = "https://$ServiceName-$($Region.Replace('-',''))-$ProjectId.a.run.app"
        Write-Host "⚠️  Could not retrieve exact URL, using constructed URL:" -ForegroundColor Yellow
    }
    
    Write-Host "🌐 Your service is available at:" -ForegroundColor Green
    Write-Host "   $serviceUrl" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "🧪 Test the deployment:" -ForegroundColor Yellow
    Write-Host "   curl $serviceUrl/health" -ForegroundColor White
    Write-Host ""
    Write-Host "📝 Update your frontend .env.local:" -ForegroundColor Yellow
    Write-Host "   NEXT_PUBLIC_API_URL=$serviceUrl" -ForegroundColor White
    Write-Host ""
    Write-Host "💡 To get the exact URL, run:" -ForegroundColor Yellow
    Write-Host "   gcloud run services describe $ServiceName --region $Region --format='value(status.url)'" -ForegroundColor White
} else {
    Write-Host ""
    Write-Host "❌ Deployment failed! Exit code: $LASTEXITCODE" -ForegroundColor Red
    Write-Host ""
    Write-Host "💡 Check the error messages above for details." -ForegroundColor Yellow
    Write-Host "💡 You can also check logs in Google Cloud Console:" -ForegroundColor Yellow
    Write-Host "   https://console.cloud.google.com/run" -ForegroundColor Cyan
    exit 1
}
