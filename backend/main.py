"""
FastAPI Backend for ForeSight
Deployed on Google Cloud Run
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os

from routers import upload, analyze, embed, chat, predict
from config import settings
from services.bigquery_service import bigquery_service
from services.vector_service import vector_service
from services.metadata_service import metadata_service

app = FastAPI(
    title="ForeSight API",
    description="Backend API for failure prediction and incident response",
    version="1.0.0"
)

# Initialize database services
@app.on_event("startup")
async def startup_event():
    """Initialize all database services on startup."""
    print("Initializing database services...")
    
    # Initialize BigQuery
    bigquery_service.init_bigquery()
    
    # Initialize Vector DB
    vector_service.init_vector_db()
    
    # Initialize Metadata Store
    metadata_service.init_metadata_store()
    
    print("Database services initialized.")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(upload.router, prefix="/api", tags=["upload"])
app.include_router(analyze.router, prefix="/api", tags=["analyze"])
app.include_router(embed.router, prefix="/api", tags=["embed"])
app.include_router(chat.router, prefix="/api", tags=["chat"])
app.include_router(predict.router, prefix="/api", tags=["predict"])


@app.get("/")
async def root():
    return {"message": "ForeSight API", "status": "healthy"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "foresight-backend"}


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )

