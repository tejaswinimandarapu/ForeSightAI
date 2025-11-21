"""
Upload endpoint: Store file in Cloud Storage → parse → chunk
"""
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from typing import Optional
import os
from datetime import datetime
import uuid

from services.storage import CloudStorageService
from services.parser import FileParser
from services.chunker import TextChunker
from services.bigquery import BigQueryService
from config import settings

router = APIRouter()


@router.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    metadata: Optional[str] = None
):
    """
    Upload a file to Cloud Storage, parse it, and chunk it for processing.
    
    Returns:
    - file_id: Unique identifier for the uploaded file
    - gcs_path: Path in Cloud Storage
    - chunks: List of text chunks
    - metadata: Parsed file metadata
    """
    try:
        # Generate unique file ID
        file_id = str(uuid.uuid4())
        timestamp = datetime.utcnow().isoformat()
        
        # Read file content
        content = await file.read()
        file_content = content.decode('utf-8', errors='ignore')
        
        # Upload to Google Cloud Storage (REQUIRED)
        storage_service = CloudStorageService()
        storage_path = f"uploads/{file_id}/{file.filename}"
        
        stored_path = await storage_service.upload_file(
            bucket_name=settings.GCS_BUCKET_NAME,
            blob_name=storage_path,
            content=content,
            content_type=file.content_type or "text/plain"
        )
        
        # Parse file content
        parser = FileParser()
        parsed_data = parser.parse(file_content, file.filename)
        
        # Chunk the content
        chunker = TextChunker(
            chunk_size=settings.CHUNK_SIZE,
            chunk_overlap=settings.CHUNK_OVERLAP
        )
        chunks = chunker.chunk_text(file_content)
        
        # Prepare response
        result = {
            "file_id": file_id,
            "filename": file.filename,
            "gcs_path": stored_path,
            "file_size": len(content),
            "content_type": file.content_type,
            "chunks": [
                {
                    "chunk_id": f"{file_id}_chunk_{i}",
                    "text": chunk,
                    "index": i,
                    "char_count": len(chunk)
                }
                for i, chunk in enumerate(chunks)
            ],
            "parsed_data": parsed_data,
            "uploaded_at": timestamp
        }
        
        # Write metrics to BigQuery (optional - fails silently if not configured)
        try:
            bigquery_service = BigQueryService()
            await bigquery_service.write_upload_metric(
                file_id=file_id,
                filename=file.filename,
                file_size=len(content),
                chunk_count=len(chunks),
                timestamp=timestamp
            )
        except Exception as bq_error:
            # BigQuery is optional, don't fail the request if it's not configured
            print(f"BigQuery write failed (optional service): {str(bq_error)}")
        
        return JSONResponse(content=result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to upload and process file: {str(e)}"
        )

