# 🚀 ForeSight Backend - Deployment Guide

## Quick Start

**Fastest way to deploy:**

```powershell
cd backend
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

## 📚 Documentation Files

I've created several guides to help you deploy:

### 1. **QUICK_DEPLOY.md** ⚡
   - Fastest deployment method
   - One-command deploy
   - **Start here if you want to deploy quickly!**

### 2. **DEPLOY_STEP_BY_STEP.md** 📖
   - Detailed step-by-step instructions
   - Complete walkthrough
   - Troubleshooting tips
   - **Use this if you want detailed guidance**

### 3. **DEPLOYMENT_CHECKLIST.md** ✅
   - Pre-deployment checklist
   - Step-by-step verification
   - Post-deployment testing
   - **Use this to ensure nothing is missed**

### 4. **DEPLOYMENT.md** 📋
   - Original deployment guide (updated)
   - Reference documentation
   - Manual deployment options

## 🛠️ Files Created

### `deploy.ps1`
Automated deployment script that:
- Enables required Google Cloud APIs
- Builds Docker image
- Deploys to Cloud Run
- Sets environment variables from `.env` file
- Returns service URL

### `.gcloudignore`
Excludes unnecessary files from deployment (venv, .env, docs, etc.)

## 📋 Prerequisites

Before deploying, make sure you have:

1. **Google Cloud Account**
   - Billing enabled
   - Project created

2. **Google Cloud SDK**
   - Install from: https://cloud.google.com/sdk/docs/install
   - Authenticate: `gcloud auth login`

3. **API Keys**
   - Gemini API Key (required)
   - Pinecone API Key (recommended)
   - MongoDB URI (optional)

4. **Environment Variables**
   - Configure `.env` file in `backend/` directory

## 🚀 Deployment Methods

### Method 1: Automated Script (Recommended)

```powershell
cd backend
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

### Method 2: Manual Deployment

```powershell
# Enable APIs
gcloud services enable cloudbuild.googleapis.com run.googleapis.com storage.googleapis.com

# Build
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend

# Deploy
gcloud run deploy foresight-backend `
  --image gcr.io/YOUR_PROJECT_ID/foresight-backend `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 2Gi `
  --set-env-vars GEMINI_API_KEY=your-key,GOOGLE_CLOUD_PROJECT=your-project-id
```

## ✅ After Deployment

1. **Get your service URL:**
   ```powershell
   gcloud run services describe foresight-backend --region us-central1 --format "value(status.url)"
   ```

2. **Test it:**
   ```powershell
   curl https://YOUR-SERVICE-URL.run.app/health
   ```

3. **Update frontend:**
   Add to `ai-failure-copilot/.env.local`:
   ```env
   NEXT_PUBLIC_API_URL=https://YOUR-SERVICE-URL.run.app
   ```

## 🔧 Troubleshooting

### Build Fails
- Check Dockerfile syntax
- Verify all files are present
- Check `.gcloudignore` isn't excluding needed files

### Deployment Fails
- Verify environment variables
- Check service account permissions
- Review Cloud Run logs

### Service Not Accessible
- Check `--allow-unauthenticated` flag
- Verify CORS settings
- Check IAM permissions

## 📞 Need Help?

1. Check `DEPLOY_STEP_BY_STEP.md` for detailed instructions
2. Review `DEPLOYMENT_CHECKLIST.md` to verify setup
3. Check Cloud Run logs: `gcloud run services logs read foresight-backend --region us-central1`

## 🎯 Next Steps

1. Deploy backend using `QUICK_DEPLOY.md`
2. Get service URL
3. Update frontend configuration
4. Test end-to-end functionality

---

**Ready to deploy? Start with `QUICK_DEPLOY.md`!** 🚀

