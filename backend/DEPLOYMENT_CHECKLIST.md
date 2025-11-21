# ✅ ForeSight Backend - Deployment Checklist

Use this checklist to ensure a successful deployment to Google Cloud Run.

## 📋 Pre-Deployment

### Google Cloud Setup
- [ ] Google Cloud account created
- [ ] Billing account linked to project
- [ ] Google Cloud SDK (gcloud) installed
- [ ] Authenticated with `gcloud auth login`
- [ ] Project created or selected
- [ ] Project ID noted: `_________________`

### API Keys & Credentials
- [ ] Gemini API Key obtained
- [ ] Pinecone API Key obtained (optional but recommended)
- [ ] MongoDB URI (if using MongoDB)
- [ ] All keys added to `.env` file

### Local Setup
- [ ] Backend code tested locally
- [ ] `.env` file configured with all variables
- [ ] Health check passes: `http://localhost:8080/health`
- [ ] Dockerfile exists and is valid

## 🚀 Deployment Steps

### Step 1: Enable APIs
- [ ] Cloud Build API enabled
- [ ] Cloud Run API enabled
- [ ] Cloud Storage API enabled
- [ ] BigQuery API enabled (if using)
- [ ] Artifact Registry API enabled

**Command:**
```powershell
gcloud services enable cloudbuild.googleapis.com run.googleapis.com storage.googleapis.com bigquery.googleapis.com artifactregistry.googleapis.com
```

### Step 2: Create Resources (Optional)
- [ ] Cloud Storage bucket created (if using file uploads)
- [ ] BigQuery dataset created (if using analytics)

**Commands:**
```powershell
gsutil mb -p YOUR_PROJECT_ID -l us-central1 gs://foresight-uploads
bq mk --dataset --location=US YOUR_PROJECT_ID:failure_metrics
```

### Step 3: Build & Deploy
- [ ] Docker image built successfully
- [ ] Image pushed to Container Registry
- [ ] Service deployed to Cloud Run
- [ ] Service URL obtained

**Using Script:**
```powershell
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

**Or Manual:**
```powershell
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend
gcloud run deploy foresight-backend --image gcr.io/YOUR_PROJECT_ID/foresight-backend --region us-central1 --allow-unauthenticated
```

### Step 4: Verify Deployment
- [ ] Service is running
- [ ] Health check endpoint responds: `/health`
- [ ] Root endpoint responds: `/`
- [ ] Service URL accessible: `https://________.run.app`

**Test Commands:**
```powershell
curl https://YOUR-SERVICE-URL.run.app/health
curl https://YOUR-SERVICE-URL.run.app/
```

### Step 5: Environment Variables
- [ ] All required env vars set in Cloud Run
- [ ] GEMINI_API_KEY configured
- [ ] GOOGLE_CLOUD_PROJECT configured
- [ ] GCS_BUCKET_NAME configured (if using)
- [ ] PINECONE_API_KEY configured (if using)
- [ ] CORS settings configured (FRONTEND_URL)

**Check in Console:**
- Cloud Run → foresight-backend → Edit & Deploy New Revision → Variables & Secrets

### Step 6: Frontend Integration
- [ ] Service URL copied
- [ ] Frontend `.env.local` updated with `NEXT_PUBLIC_API_URL`
- [ ] Frontend tested with new backend URL
- [ ] CORS working correctly

## 🧪 Post-Deployment Testing

### API Endpoints
- [ ] `GET /health` - Returns healthy status
- [ ] `GET /` - Returns API info
- [ ] `GET /docs` - Swagger UI accessible
- [ ] `POST /api/upload` - File upload works
- [ ] `POST /api/analyze` - Analysis works
- [ ] `POST /api/chat` - Chat works (if RAG enabled)
- [ ] `POST /api/predict` - Prediction works

### Monitoring
- [ ] Logs accessible in Cloud Console
- [ ] No critical errors in logs
- [ ] Service metrics visible
- [ ] Response times acceptable

## 📊 Configuration Review

### Service Settings
- [ ] Memory: 2Gi (or appropriate)
- [ ] CPU: 2 (or appropriate)
- [ ] Timeout: 300s
- [ ] Max instances: 10 (or appropriate)
- [ ] Min instances: 0 (for cost savings)
- [ ] Authentication: Unauthenticated (or configured)

### Security
- [ ] Service account configured (if needed)
- [ ] IAM permissions set correctly
- [ ] CORS configured properly
- [ ] API keys secured (not in code)

## 🎯 Final Verification

- [ ] All tests passing
- [ ] Frontend can connect to backend
- [ ] No errors in Cloud Run logs
- [ ] Service is stable
- [ ] Documentation updated with service URL

## 📝 Notes

**Service URL:** `_________________________________`

**Project ID:** `_________________________________`

**Region:** `_________________________________`

**Deployment Date:** `_________________________________`

## 🆘 If Something Goes Wrong

1. **Check Logs:**
   ```powershell
   gcloud run services logs read foresight-backend --region us-central1
   ```

2. **Check Service Status:**
   ```powershell
   gcloud run services describe foresight-backend --region us-central1
   ```

3. **Review Environment Variables:**
   - Cloud Run Console → foresight-backend → Variables & Secrets

4. **Check Build Logs:**
   - Cloud Build Console → Build History

5. **Common Issues:**
   - Missing environment variables
   - Incorrect API keys
   - CORS configuration
   - Service account permissions
   - Build failures (check Dockerfile)

## ✅ Deployment Complete!

Once all items are checked, your ForeSight backend is successfully deployed! 🎉

