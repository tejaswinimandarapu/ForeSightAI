# 🚀 ForeSight Backend - Step-by-Step Cloud Run Deployment

This guide will walk you through deploying your ForeSight backend to Google Cloud Run.

## 📋 Prerequisites Checklist

Before starting, make sure you have:

- [ ] Google Cloud account with billing enabled
- [ ] Google Cloud SDK (gcloud) installed
- [ ] Docker installed (optional, for local testing)
- [ ] Your API keys ready:
  - [ ] Gemini API Key
  - [ ] Pinecone API Key (optional but recommended)
  - [ ] MongoDB URI (optional)

## Step 1: Install Google Cloud SDK

### Windows (PowerShell)
```powershell
# Download and install from:
# https://cloud.google.com/sdk/docs/install

# Or use Chocolatey:
choco install gcloudsdk
```

### Verify Installation
```powershell
gcloud --version
```

## Step 2: Authenticate with Google Cloud

```powershell
gcloud auth login
```

This will open a browser window for you to sign in.

## Step 3: Create or Select a Google Cloud Project

### Option A: Create New Project
```powershell
gcloud projects create YOUR_PROJECT_ID --name="ForeSight"
gcloud config set project YOUR_PROJECT_ID
```

### Option B: Use Existing Project
```powershell
gcloud config set project YOUR_EXISTING_PROJECT_ID
```

**Note:** Replace `YOUR_PROJECT_ID` with your actual project ID.

## Step 4: Enable Billing

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Navigate to **Billing** → **Link a billing account**
3. Link your project to a billing account

**Note:** Cloud Run has a free tier, but billing must be enabled.

## Step 5: Enable Required APIs

Run this command to enable all required APIs:

```powershell
gcloud services enable `
  cloudbuild.googleapis.com `
  run.googleapis.com `
  storage.googleapis.com `
  bigquery.googleapis.com `
  artifactregistry.googleapis.com
```

## Step 6: Create Cloud Storage Bucket (Optional but Recommended)

```powershell
gsutil mb -p YOUR_PROJECT_ID -l us-central1 gs://foresight-uploads
```

**Note:** Replace `YOUR_PROJECT_ID` with your project ID.

## Step 7: Set Up Environment Variables

### Option A: Use .env File (Recommended)

1. Make sure your `.env` file in the `backend/` directory has all required variables:

```env
# REQUIRED
GEMINI_API_KEY=your-gemini-api-key
GOOGLE_CLOUD_PROJECT=your-project-id
GCS_BUCKET_NAME=foresight-uploads

# RECOMMENDED
PINECONE_API_KEY=your-pinecone-api-key
PINECONE_INDEX_NAME=failure-logs
PINECONE_ENVIRONMENT=us-east-1

# OPTIONAL
BIGQUERY_DATASET=
BIGQUERY_TABLE_LOGS=
BIGQUERY_TABLE_PREDICTIONS=
MONGODB_URI=
METADATA_DB_URI=
FRONTEND_URL=https://your-frontend-url.com
```

### Option B: Set Manually During Deployment

You can set environment variables manually in the deployment command (see Step 8).

## Step 8: Deploy to Cloud Run

### Option A: Using the Deployment Script (Easiest)

From the `backend/` directory:

```powershell
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID -Region us-central1 -ServiceName foresight-backend
```

The script will:
- Enable required APIs
- Build the Docker image
- Deploy to Cloud Run
- Set environment variables from your `.env` file

### Option B: Manual Deployment

#### 8.1 Build the Docker Image

```powershell
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend
```

#### 8.2 Deploy to Cloud Run

```powershell
gcloud run deploy foresight-backend `
  --image gcr.io/YOUR_PROJECT_ID/foresight-backend `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 2Gi `
  --cpu 2 `
  --timeout 300 `
  --max-instances 10 `
  --set-env-vars GEMINI_API_KEY=your-key,GOOGLE_CLOUD_PROJECT=your-project-id,GCS_BUCKET_NAME=foresight-uploads,PINECONE_API_KEY=your-pinecone-key
```

**Important:** Replace all placeholder values with your actual values!

## Step 9: Get Your Service URL

After deployment, get your service URL:

```powershell
gcloud run services describe foresight-backend --region us-central1 --format "value(status.url)"
```

Or check in the [Cloud Run Console](https://console.cloud.google.com/run).

## Step 10: Test Your Deployment

### Health Check
```powershell
curl https://YOUR-SERVICE-URL.run.app/health
```

Expected response:
```json
{
  "status": "healthy",
  "service": "foresight-backend"
}
```

### Root Endpoint
```powershell
curl https://YOUR-SERVICE-URL.run.app/
```

## Step 11: Update Frontend Configuration

Update your frontend `.env.local` file:

```env
NEXT_PUBLIC_API_URL=https://YOUR-SERVICE-URL.run.app
```

## 🔧 Troubleshooting

### Build Fails
- Check that all required APIs are enabled
- Verify your project ID is correct
- Check Dockerfile syntax

### Deployment Fails
- Verify environment variables are set correctly
- Check service account permissions
- Review Cloud Run logs: `gcloud run services logs read foresight-backend --region us-central1`

### Service Not Accessible
- Check that `--allow-unauthenticated` flag is set
- Verify CORS settings in your code
- Check Cloud Run IAM permissions

### Environment Variables Not Working
- Verify variables are set in Cloud Run console
- Check variable names match your code
- Review startup logs for errors

## 📊 Monitoring

### View Logs
```powershell
gcloud run services logs read foresight-backend --region us-central1
```

### View Service Details
```powershell
gcloud run services describe foresight-backend --region us-central1
```

### Monitor in Console
Visit: [Cloud Run Console](https://console.cloud.google.com/run)

## 🔄 Updating Your Deployment

To update your deployment after making code changes:

```powershell
# Just run the deployment script again
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

Or manually:
```powershell
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend
gcloud run deploy foresight-backend --image gcr.io/YOUR_PROJECT_ID/foresight-backend --region us-central1
```

## 💰 Cost Estimation

Cloud Run pricing (approximate):
- **Free Tier**: 2 million requests/month, 360,000 GB-seconds, 180,000 vCPU-seconds
- **After Free Tier**: ~$0.40 per million requests, $0.00002400 per GB-second

For development/testing, you'll likely stay within the free tier.

## ✅ Deployment Checklist

- [ ] Google Cloud SDK installed
- [ ] Authenticated with `gcloud auth login`
- [ ] Project created/selected
- [ ] Billing enabled
- [ ] Required APIs enabled
- [ ] Cloud Storage bucket created (optional)
- [ ] Environment variables configured
- [ ] Docker image built successfully
- [ ] Service deployed to Cloud Run
- [ ] Service URL obtained
- [ ] Health check passes
- [ ] Frontend updated with new API URL

## 🎉 You're Done!

Your ForeSight backend is now deployed to Cloud Run! 🚀

