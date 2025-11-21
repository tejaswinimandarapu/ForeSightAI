# ⚡ Quick Deploy Guide - ForeSight Backend

## 🚀 Fastest Way to Deploy

### Prerequisites
1. Google Cloud account with billing enabled
2. Google Cloud SDK installed (`gcloud`) - **See `INSTALL_GCLOUD.md` for installation instructions**
3. Your `.env` file configured

### One-Command Deploy

From the `backend/` directory:

```powershell
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

That's it! The script handles everything.

## 📝 Before Running

1. **Set your project ID:**
   ```powershell
   gcloud config set project YOUR_PROJECT_ID
   ```

2. **Make sure your `.env` file is configured:**
   ```env
   GEMINI_API_KEY=your-key
   GOOGLE_CLOUD_PROJECT=your-project-id
   GCS_BUCKET_NAME=foresight-uploads
   PINECONE_API_KEY=your-key
   ```

3. **Run the deployment:**
   ```powershell
   .\deploy.ps1 -ProjectId YOUR_PROJECT_ID
   ```

## 🎯 What Happens

1. ✅ Enables required Google Cloud APIs
2. ✅ Builds Docker image
3. ✅ Deploys to Cloud Run
4. ✅ Sets environment variables
5. ✅ Returns your service URL

## 📍 After Deployment

1. **Get your service URL:**
   The script will display it, or run:
   ```powershell
   gcloud run services describe foresight-backend --region us-central1 --format "value(status.url)"
   ```

2. **Update frontend:**
   Add to `ai-failure-copilot/.env.local`:
   ```env
   NEXT_PUBLIC_API_URL=https://YOUR-SERVICE-URL.run.app
   ```

3. **Test it:**
   ```powershell
   curl https://YOUR-SERVICE-URL.run.app/health
   ```

## 🔧 Manual Deployment (If Script Fails)

```powershell
# 1. Enable APIs
gcloud services enable cloudbuild.googleapis.com run.googleapis.com storage.googleapis.com

# 2. Build
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend

# 3. Deploy
gcloud run deploy foresight-backend `
  --image gcr.io/YOUR_PROJECT_ID/foresight-backend `
  --platform managed `
  --region us-central1 `
  --allow-unauthenticated `
  --memory 2Gi `
  --set-env-vars GEMINI_API_KEY=your-key,GOOGLE_CLOUD_PROJECT=your-project-id
```

## ❓ Need Help?

See `DEPLOY_STEP_BY_STEP.md` for detailed instructions.

