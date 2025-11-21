# ForeSight Backend

FastAPI backend for the ForeSight application, designed to run on Google Cloud Run.

## Features

- **File Upload**: Store files in Cloud Storage, parse, and chunk
- **AI Analysis**: Use Google Gemini for anomaly detection, failure prediction, root cause analysis, and recovery steps
- **Embeddings**: Generate and store embeddings in MongoDB/Pinecone
- **RAG Chat**: Question-answering on logs using Retrieval Augmented Generation
- **Predictions**: Risk score and time-to-failure estimation
- **Metrics**: Write analytics to BigQuery

## API Endpoints

### POST `/api/upload`
Upload a file to Cloud Storage, parse it, and chunk it.

**Request**: Multipart form data with `file` field

**Response**:
```json
{
  "file_id": "uuid",
  "filename": "example.log",
  "gcs_path": "uploads/uuid/example.log",
  "chunks": [...],
  "parsed_data": {...}
}
```

### POST `/api/analyze`
Analyze logs using Gemini AI.

**Request**:
```json
{
  "file_id": "uuid",
  "chunks": ["chunk1", "chunk2"],
  "context": {},
  "focus_areas": ["anomaly", "failure"]
}
```

### POST `/api/embed`
Generate embeddings and store in MongoDB/Pinecone.

**Request**:
```json
{
  "file_id": "uuid",
  "chunks": [
    {
      "chunk_id": "chunk_1",
      "text": "log content...",
      "metadata": {}
    }
  ],
  "store_in": "both"
}
```

### POST `/api/chat`
RAG-based Q&A on logs.

**Request**:
```json
{
  "question": "What caused the error?",
  "file_id": "uuid",
  "use_rag": true,
  "vector_store": "pinecone",
  "top_k": 5
}
```

### POST `/api/predict`
Predict risk score and time-to-failure.

**Request**:
```json
{
  "file_id": "uuid",
  "analysis_data": {},
  "historical_data": [],
  "system_metrics": {}
}
```

## Setup

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your credentials
```

3. Run the server:
```bash
uvicorn main:app --reload --port 8080
```

### Cloud Run Deployment

1. Build the Docker image:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/ai-failure-copilot-backend
```

2. Deploy to Cloud Run:
```bash
gcloud run deploy ai-failure-copilot-backend \
  --image gcr.io/PROJECT_ID/ai-failure-copilot-backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=your-key,GOOGLE_CLOUD_PROJECT=your-project
```

## Environment Variables

See `.env.example` for all required environment variables.

## Project Structure

```
backend/
├── main.py              # FastAPI app
├── config.py            # Configuration
├── routers/             # API route handlers
│   ├── upload.py
│   ├── analyze.py
│   ├── embed.py
│   ├── chat.py
│   └── predict.py
├── services/            # Business logic
│   ├── storage.py       # Cloud Storage
│   ├── parser.py        # File parsing
│   ├── chunker.py       # Text chunking
│   ├── gemini.py        # Gemini API
│   ├── embedding.py     # Embeddings
│   ├── mongodb.py       # MongoDB
│   ├── pinecone_service.py  # Pinecone
│   ├── rag.py           # RAG service
│   └── bigquery.py      # BigQuery
├── requirements.txt
├── Dockerfile
└── README.md
```

