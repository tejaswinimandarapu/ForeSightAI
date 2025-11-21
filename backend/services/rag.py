"""
RAG (Retrieval Augmented Generation) service
"""
from typing import List, Dict, Any, Optional
from services.embedding import EmbeddingService
from services.mongodb import MongoDBService
from services.pinecone_service import PineconeService
from config import settings


class RAGService:
    """Service for RAG operations."""
    
    def __init__(self):
        self.mongodb_service = None
        self.pinecone_service = None
        
        # Initialize embedding service (required for RAG)
        try:
            self.embedding_service = EmbeddingService()
        except Exception as e:
            # Embedding service might fail if GEMINI_API_KEY not set
            # This is OK for basic RAG without embeddings
            print(f"Embedding service initialization warning: {str(e)}")
            self.embedding_service = None
        
        # Initialize services if configured
        try:
            if settings.MONGODB_URI:
                self.mongodb_service = MongoDBService()
        except Exception as e:
            print(f"MongoDB service not available: {str(e)}")
        
        try:
            if settings.PINECONE_API_KEY:
                self.pinecone_service = PineconeService()
        except Exception as e:
            print(f"Pinecone service not available: {str(e)}")
    
    async def retrieve(
        self,
        query: str,
        file_id: Optional[str] = None,
        top_k: int = 5,
        vector_store: str = "pinecone"
    ) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for a query.
        
        Args:
            query: Query text
            file_id: Optional file filter
            top_k: Number of results
            vector_store: Which vector store to use
            
        Returns:
            List of relevant documents
        """
        results = []
        
        if vector_store == "pinecone" and self.pinecone_service:
            results = await self.pinecone_service.query(
                query=query,
                file_id=file_id,
                top_k=top_k
            )
        elif vector_store == "mongodb" and self.mongodb_service:
            results = await self.mongodb_service.similarity_search(
                query=query,
                file_id=file_id,
                top_k=top_k
            )
        elif vector_store == "both":
            # Combine results from both stores
            pinecone_results = []
            mongodb_results = []
            
            if self.pinecone_service:
                pinecone_results = await self.pinecone_service.query(
                    query=query,
                    file_id=file_id,
                    top_k=top_k
                )
            
            if self.mongodb_service:
                mongodb_results = await self.mongodb_service.similarity_search(
                    query=query,
                    file_id=file_id,
                    top_k=top_k
                )
            
            # Merge and deduplicate
            seen_ids = set()
            for result in pinecone_results + mongodb_results:
                chunk_id = result.get("chunk_id")
                if chunk_id not in seen_ids:
                    results.append(result)
                    seen_ids.add(chunk_id)
            
            # Sort by score and limit
            results.sort(key=lambda x: x.get("score", 0), reverse=True)
            results = results[:top_k]
        
        return results

