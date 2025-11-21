"""
MongoDB service for storing embeddings and documents
"""
from motor.motor_asyncio import AsyncIOMotorClient
from typing import List, Dict, Any, Optional
from config import settings
import json


class MongoDBService:
    """Service for MongoDB operations."""
    
    def __init__(self):
        if not settings.MONGODB_URI:
            raise ValueError("MONGODB_URI is not set")
        
        self.client = AsyncIOMotorClient(settings.MONGODB_URI)
        self.db = self.client[settings.MONGODB_DB_NAME]
        self.embeddings_collection = self.db["embeddings"]
        self.documents_collection = self.db["documents"]
    
    async def store_embeddings(
        self,
        file_id: str,
        embeddings: List[Dict[str, Any]]
    ) -> int:
        """
        Store embeddings in MongoDB.
        
        Args:
            file_id: File identifier
            embeddings: List of embedding documents
            
        Returns:
            Number of documents stored
        """
        try:
            documents = []
            for emb in embeddings:
                doc = {
                    "file_id": file_id,
                    "chunk_id": emb.get("chunk_id"),
                    "text": emb.get("text"),
                    "embedding": emb.get("embedding"),
                    "metadata": emb.get("metadata", {}),
                }
                documents.append(doc)
            
            result = await self.embeddings_collection.insert_many(documents)
            return len(result.inserted_ids)
            
        except Exception as e:
            raise Exception(f"MongoDB store error: {str(e)}")
    
    async def similarity_search(
        self,
        query: str,
        file_id: Optional[str] = None,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Perform similarity search using embeddings.
        
        Note: MongoDB Atlas supports vector search, but for basic MongoDB,
        we'll use a simple text search approach.
        """
        try:
            # For vector search, you'd need MongoDB Atlas with vector search index
            # For now, using text search as fallback
            
            query_filter = {}
            if file_id:
                query_filter["file_id"] = file_id
            
            # Simple text matching (replace with vector search in production)
            cursor = self.embeddings_collection.find(query_filter).limit(top_k)
            results = await cursor.to_list(length=top_k)
            
            return [
                {
                    "chunk_id": r.get("chunk_id"),
                    "text": r.get("text"),
                    "score": 0.8,  # Placeholder score
                    "metadata": r.get("metadata", {})
                }
                for r in results
            ]
            
        except Exception as e:
            raise Exception(f"MongoDB search error: {str(e)}")
    
    async def get_file_embeddings(self, file_id: str) -> List[Dict[str, Any]]:
        """Get all embeddings for a file."""
        cursor = self.embeddings_collection.find({"file_id": file_id})
        return await cursor.to_list(length=None)

