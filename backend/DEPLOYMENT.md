# Deployment Guide for ForeSight Backend

## Prerequisites

1. Google Cloud Project with billing enabled
2. Google Cloud SDK (gcloud) installed and configured
3. Docker installed (for local testing)
4. API Keys:
   - Gemini API Key
   - MongoDB URI (if using MongoDB)
   - Pinecone API Key (if using Pinecone)

## Local Development Setup

1. **Create virtual environment:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your credentials
```

4. **Run the server:**
```bash
uvicorn main:app --reload --port 8080
```

The API will be available at `http://localhost:8080`

## Google Cloud Setup

### 1. Enable Required APIs

```bash
gcloud services enable \
  cloudbuild.googleapis.com \
  run.googleapis.com \
  storage.googleapis.com \
  bigquery.googleapis.com
```

### 2. Create Cloud Storage Bucket

```bash
gsutil mb -p YOUR_PROJECT_ID -l us-central1 gs://ai-failure-copilot-uploads
```

### 3. Create BigQuery Dataset

```bash
bq mk --dataset --location=US YOUR_PROJECT_ID:failure_metrics
```

### 4. Set Up Service Account

```bash
# Create service account
gcloud iam service-accounts create ai-copilot-backend \
  --display-name="AI Copilot Backend Service Account"

# Grant necessary permissions
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:ai-copilot-backend@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/storage.admin"

gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member="serviceAccount:ai-copilot-backend@YOUR_PROJECT_ID.iam.gserviceaccount.com" \
  --role="roles/bigquery.dataEditor"
```

## Deploy to Cloud Run

### 🚀 Quick Deploy (Recommended)

**Use the automated deployment script:**

```powershell
.\deploy.ps1 -ProjectId YOUR_PROJECT_ID
```

This script automatically:
- Enables required APIs
- Builds the Docker image
- Deploys to Cloud Run
- Sets environment variables from your `.env` file

**See `QUICK_DEPLOY.md` for quick start or `DEPLOY_STEP_BY_STEP.md` for detailed instructions.**

### Option 1: Using Cloud Build (Manual)

1. **Build and deploy:**
```bash
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/foresight-backend

gcloud run deploy foresight-backend \
  --image gcr.io/YOUR_PROJECT_ID/foresight-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=your-key,GOOGLE_CLOUD_PROJECT=YOUR_PROJECT_ID,GCS_BUCKET_NAME=foresight-uploads,PINECONE_API_KEY=your-pinecone-key,PINECONE_INDEX_NAME=failure-logs \
  --memory 2Gi \
  --cpu 2 \
  --timeout 300 \
  --max-instances 10
```

### Option 2: Using Docker (Local Testing)

1. **Build Docker image:**
```bash
docker build -t foresight-backend .
```

2. **Test locally:**
```bash
docker run -p 8080:8080 \
  -e GEMINI_API_KEY=your-key \
  -e GOOGLE_CLOUD_PROJECT=your-project \
  foresight-backend
```

3. **Push to Container Registry:**
```bash
docker tag foresight-backend gcr.io/YOUR_PROJECT_ID/foresight-backend
docker push gcr.io/YOUR_PROJECT_ID/foresight-backend
```

## Environment Variables

Set these in Cloud Run:

- `GEMINI_API_KEY`: Your Google Gemini API key
- `GOOGLE_CLOUD_PROJECT`: Your GCP project ID
- `GCS_BUCKET_NAME`: Cloud Storage bucket name
- `MONGODB_URI`: MongoDB connection string (optional)
- `MONGODB_DB_NAME`: MongoDB database name
- `PINECONE_API_KEY`: Pinecone API key (optional)
- `PINECONE_INDEX_NAME`: Pinecone index name
- `PINECONE_ENVIRONMENT`: Pinecone environment
- `BIGQUERY_DATASET`: BigQuery dataset name
- `BIGQUERY_TABLE`: BigQuery table name
- `FRONTEND_URL`: Frontend URL for CORS

## Update Frontend Configuration

After deployment, get your service URL:

```bash
gcloud run services describe foresight-backend --region us-central1 --format "value(status.url)"
```

Then update your frontend `.env.local`:

```env
NEXT_PUBLIC_API_URL=https://foresight-backend-xxxxx.run.app
```

## Testing the Deployment

1. **Health check:**
```bash
curl https://your-service-url.run.app/health
```

2. **Test upload:**
```bash
curl -X POST https://your-service-url.run.app/api/upload \
  -F "file=@test.log"
```

## Monitoring

- View logs: `gcloud run services logs read foresight-backend --region us-central1`
- Monitor in Cloud Console: Cloud Run → foresight-backend
- Get service URL: `gcloud run services describe foresight-backend --region us-central1 --format "value(status.url)"`

## Troubleshooting

1. **CORS errors**: Ensure `FRONTEND_URL` is set correctly
2. **Storage errors**: Check service account permissions
3. **Gemini API errors**: Verify API key is valid
4. **BigQuery errors**: Ensure dataset and table exist

