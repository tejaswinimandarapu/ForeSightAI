"""
Chat endpoint: RAG-based Q&A on logs
"""
from fastapi import APIRouter, HTTPException, Body
from fastapi.responses import JSONResponse, StreamingResponse
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

from services.rag import RAGService
from services.gemini import GeminiService
from services.mongodb import MongoDBService
from services.pinecone_service import PineconeService
from config import settings

router = APIRouter()


class ChatRequest(BaseModel):
    question: str
    file_id: Optional[str] = None
    context: Optional[Dict[str, Any]] = None
    use_rag: bool = True
    vector_store: Optional[str] = "pinecone"  # "mongodb", "pinecone", or "both"
    top_k: int = 5


@router.post("/chat")
async def chat_with_logs(request: ChatRequest):
    """
    Answer questions about logs using RAG (Retrieval Augmented Generation).
    
    Process:
    1. Generate embedding for the question
    2. Retrieve relevant chunks from vector store
    3. Use Gemini to generate answer based on retrieved context
    """
    try:
        rag_service = RAGService()
        gemini_service = GeminiService()
        
        retrieved_context = []
        
        # Retrieve relevant chunks using RAG
        if request.use_rag:
            if request.vector_store in ["mongodb", "both"]:
                if settings.MONGODB_URI:
                    try:
                        mongodb_service = MongoDBService()
                        mongodb_results = await mongodb_service.similarity_search(
                            query=request.question,
                            file_id=request.file_id,
                            top_k=request.top_k
                        )
                        retrieved_context.extend(mongodb_results)
                    except Exception as e:
                        # MongoDB not available, continue without it
                        pass
                # If MongoDB not configured, skip silently
            
            if request.vector_store in ["pinecone", "both"]:
                if settings.PINECONE_API_KEY:
                    try:
                        pinecone_service = PineconeService()
                        pinecone_results = await pinecone_service.query(
                            query=request.question,
                            file_id=request.file_id,
                            top_k=request.top_k
                        )
                        retrieved_context.extend(pinecone_results)
                    except Exception as e:
                        # Pinecone not available, continue without it
                        pass
                # If Pinecone not configured, skip silently
        
        # Prepare context for Gemini
        context_text = "\n\n".join([
            f"Context {i+1}:\n{ctx.get('text', '')}"
            for i, ctx in enumerate(retrieved_context[:request.top_k])
        ])
        
        # Generate answer using Gemini
        prompt = f"""
        Based on the following log data and context, answer the user's question.
        
        User Question: {request.question}
        
        Relevant Log Context:
        {context_text if context_text else "No specific context retrieved."}
        
        Please provide:
        1. A direct answer to the question
        2. Relevant evidence from the logs
        3. Any additional insights or recommendations
        
        If the context doesn't contain enough information, say so clearly.
        """
        
        if request.context:
            prompt += f"\n\nAdditional Context:\n{request.context}"
        
        answer = await gemini_service.generate(
            prompt=prompt,
            temperature=0.3
        )
        
        # Prepare response
        response = {
            "question": request.question,
            "answer": answer,
            "sources": [
                {
                    "chunk_id": ctx.get("chunk_id"),
                    "text": ctx.get("text", "")[:200] + "...",
                    "score": ctx.get("score", 0.0)
                }
                for ctx in retrieved_context[:request.top_k]
            ],
            "file_id": request.file_id,
            "timestamp": datetime.utcnow().isoformat()
        }
        
        return JSONResponse(content=response)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Chat request failed: {str(e)}"
        )

