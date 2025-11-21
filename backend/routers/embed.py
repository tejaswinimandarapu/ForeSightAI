"""
Embed endpoint: Store embeddings in MongoDB/Pinecone
"""
from fastapi import APIRouter, HTTPException, Body
from fastapi.responses import JSONResponse
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

from services.embedding import EmbeddingService
from services.mongodb import MongoDBService
from services.pinecone_service import PineconeService
from config import settings

router = APIRouter()


class EmbedRequest(BaseModel):
    file_id: str
    chunks: List[Dict[str, Any]]  # List of chunks with text and metadata
    store_in: Optional[str] = "both"  # "mongodb", "pinecone", or "both"


@router.post("/embed")
async def create_and_store_embeddings(request: EmbedRequest):
    """
    Generate embeddings for chunks and store them in MongoDB and/or Pinecone.
    
    Each chunk should have:
    - text: The text content
    - chunk_id: Unique identifier
    - metadata: Additional metadata (optional)
    """
    try:
        embedding_service = EmbeddingService()
        results = {
            "file_id": request.file_id,
            "embeddings_created": 0,
            "mongodb_stored": 0,
            "pinecone_stored": 0,
            "errors": []
        }
        
        # Generate embeddings for all chunks
        embeddings_data = []
        for chunk in request.chunks:
            try:
                text = chunk.get("text", "")
                chunk_id = chunk.get("chunk_id", "")
                metadata = chunk.get("metadata", {})
                
                # Generate embedding
                embedding = await embedding_service.generate_embedding(text)
                
                embeddings_data.append({
                    "chunk_id": chunk_id,
                    "text": text,
                    "embedding": embedding,
                    "metadata": {
                        **metadata,
                        "file_id": request.file_id,
                        "created_at": datetime.utcnow().isoformat()
                    }
                })
                results["embeddings_created"] += 1
                
            except Exception as e:
                results["errors"].append({
                    "chunk_id": chunk.get("chunk_id", "unknown"),
                    "error": str(e)
                })
        
        # Store in MongoDB
        if request.store_in in ["mongodb", "both"]:
            if settings.MONGODB_URI:
                try:
                    mongodb_service = MongoDBService()
                    stored = await mongodb_service.store_embeddings(
                        file_id=request.file_id,
                        embeddings=embeddings_data
                    )
                    results["mongodb_stored"] = stored
                except Exception as e:
                    results["errors"].append({
                        "service": "mongodb",
                        "error": str(e)
                    })
            else:
                results["errors"].append({
                    "service": "mongodb",
                    "error": "MongoDB not configured (MONGODB_URI not set)"
                })
        
        # Store in Pinecone
        if request.store_in in ["pinecone", "both"]:
            try:
                pinecone_service = PineconeService()
                stored = await pinecone_service.upsert_embeddings(
                    file_id=request.file_id,
                    embeddings=embeddings_data
                )
                results["pinecone_stored"] = stored
            except Exception as e:
                results["errors"].append({
                    "service": "pinecone",
                    "error": str(e)
                })
        
        results["timestamp"] = datetime.utcnow().isoformat()
        
        return JSONResponse(content=results)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create and store embeddings: {str(e)}"
        )

