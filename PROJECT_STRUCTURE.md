# ForeSight - Project Structure

## Overview

This project consists of:
1. **Frontend**: Next.js application (`ai-failure-copilot/`)
2. **Backend**: FastAPI application (`backend/`) designed for Google Cloud Run

## Project Structure

```
project 1/
├── ai-failure-copilot/          # Next.js Frontend
│   ├── src/
│   │   ├── app/
│   │   │   ├── api/              # Legacy API routes (can be removed)
│   │   │   └── page.tsx          # Main UI component
│   │   └── lib/
│   │       ├── api-config.ts     # Backend API configuration
│   │       ├── api-service.ts    # API client for FastAPI backend
│   │       └── ...                # Other utilities
│   └── package.json
│
└── backend/                      # FastAPI Backend
    ├── main.py                   # FastAPI app entry point
    ├── config.py                 # Configuration settings
    ├── routers/                  # API route handlers
    │   ├── upload.py            # POST /api/upload
    │   ├── analyze.py           # POST /api/analyze
    │   ├── embed.py             # POST /api/embed
    │   ├── chat.py              # POST /api/chat
    │   └── predict.py           # POST /api/predict
    ├── services/                 # Business logic
    │   ├── storage.py           # Cloud Storage
    │   ├── parser.py            # File parsing
    │   ├── chunker.py           # Text chunking
    │   ├── gemini.py            # Gemini API
    │   ├── embedding.py         # Embedding generation
    │   ├── mongodb.py           # MongoDB service
    │   ├── pinecone_service.py  # Pinecone service
    │   ├── rag.py               # RAG service
    │   └── bigquery.py          # BigQuery service
    ├── requirements.txt
    ├── Dockerfile
    └── README.md
```

## API Endpoints

### Backend (FastAPI)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/upload` | POST | Upload file → Cloud Storage → parse → chunk |
| `/api/analyze` | POST | Gemini analysis (anomaly, failure, root cause, recovery) |
| `/api/embed` | POST | Generate & store embeddings (MongoDB/Pinecone) |
| `/api/chat` | POST | RAG-based Q&A on logs |
| `/api/predict` | POST | Risk score + time-to-failure estimate |

### Data Flow

1. **Upload Flow:**
   ```
   Frontend → /api/upload → Cloud Storage → Parse → Chunk → Return file_id + chunks
   ```

2. **Analysis Flow:**
   ```
   Frontend → /api/analyze (with file_id + chunks) → Gemini API → Return analysis
   ```

3. **Embedding Flow:**
   ```
   Frontend → /api/embed (with chunks) → Generate embeddings → Store in MongoDB/Pinecone
   ```

4. **Chat Flow:**
   ```
   Frontend → /api/chat (with question + file_id) → RAG retrieval → Gemini → Return answer
   ```

5. **Prediction Flow:**
   ```
   Frontend → /api/predict (with file_id + analysis) → Gemini → Return risk score + TTF
   ```

6. **Metrics:**
   ```
   All endpoints → BigQuery (for analytics)
   ```

## Technology Stack

### Frontend
- Next.js 16 (App Router)
- React 19
- TypeScript
- TailwindCSS
- Recharts

### Backend
- FastAPI
- Python 3.11
- Google Cloud Storage
- Google Gemini API
- MongoDB (optional)
- Pinecone (optional)
- Google BigQuery

## Setup Instructions

### Backend Setup

1. Navigate to backend directory
2. Create virtual environment: `python -m venv venv`
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and fill in credentials
5. Run: `uvicorn main:app --reload --port 8080`

See `backend/DEPLOYMENT.md` for Cloud Run deployment.

### Frontend Setup

1. Navigate to `ai-failure-copilot` directory
2. Install dependencies: `npm install`
3. Create `.env.local` with `NEXT_PUBLIC_API_URL=http://localhost:8080`
4. Run: `npm run dev`

## Environment Variables

### Backend (.env)
- `GEMINI_API_KEY`
- `GOOGLE_CLOUD_PROJECT`
- `GCS_BUCKET_NAME`
- `MONGODB_URI` (optional)
- `PINECONE_API_KEY` (optional)
- `BIGQUERY_DATASET`
- `BIGQUERY_TABLE`

### Frontend (.env.local)
- `NEXT_PUBLIC_API_URL` (e.g., `http://localhost:8080` or Cloud Run URL)

## Next Steps

1. **Set up Google Cloud resources:**
   - Create Cloud Storage bucket
   - Create BigQuery dataset
   - Set up service account

2. **Get API keys:**
   - Gemini API key from Google AI Studio
   - MongoDB URI (if using MongoDB)
   - Pinecone API key (if using Pinecone)

3. **Deploy backend to Cloud Run:**
   - Follow `backend/DEPLOYMENT.md`

4. **Update frontend:**
   - Set `NEXT_PUBLIC_API_URL` to your Cloud Run URL
   - Deploy frontend (Vercel, etc.)

5. **Enhancements:**
   - Replace placeholder embedding service with actual model
   - Add authentication/authorization
   - Implement proper error handling
   - Add rate limiting
   - Set up monitoring and alerting

