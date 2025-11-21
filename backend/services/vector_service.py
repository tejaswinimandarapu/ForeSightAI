"""Vector database service for embeddings."""
from typing import List, Dict, Any, Optional
from utils.env import get_env
import os


class VectorService:
    """Service for vector database operations."""
    
    def __init__(self):
        self.client = None
        self.index = None
        self.api_key = None
        self.index_name = None
        self.enabled = False
        self.db_type = None  # 'pinecone' or 'mongodb'
    
    def init_vector_db(self) -> bool:
        """Initialize vector database (Pinecone or MongoDB Atlas)."""
        # Check which vector DB is configured
        # Try PINECONE_API_KEY first (from config), then VECTOR_DB_API_KEY (legacy)
        pinecone_key = get_env("PINECONE_API_KEY") or get_env("VECTOR_DB_API_KEY")
        mongodb_uri = get_env("MONGODB_URI") or get_env("METADATA_DB_URI")
        
        if pinecone_key:
            return self._init_pinecone(pinecone_key)
        elif mongodb_uri:
            return self._init_mongodb_atlas(mongodb_uri)
        else:
            print("No vector database configured (PINECONE_API_KEY or MONGODB_URI)")
            return False
    
    def _init_pinecone(self, api_key: str) -> bool:
        """Initialize Pinecone."""
        try:
            from pinecone import Pinecone, ServerlessSpec
            
            self.api_key = api_key
            self.index_name = get_env("VECTOR_DB_INDEX", "failure-logs")
            self.db_type = "pinecone"
            
            self.client = Pinecone(api_key=api_key)
            self._ensure_pinecone_index()
            self.index = self.client.Index(self.index_name)
            self.enabled = True
            
            print(f"Pinecone initialized: {self.index_name}")
            return True
            
        except Exception as e:
            print(f"Pinecone initialization failed: {str(e)}")
            self.enabled = False
            return False
    
    def _init_mongodb_atlas(self, uri: str) -> bool:
        """Initialize MongoDB Atlas Vector Search."""
        try:
            from motor.motor_asyncio import AsyncIOMotorClient
            from pymongo import MongoClient
            
            self.db_type = "mongodb"
            self.client = AsyncIOMotorClient(uri)
            db_name = get_env("METADATA_DB_NAME", "failure_copilot")
            self.db = self.client[db_name]
            self.collection = self.db["embeddings"]
            self.enabled = True
            
            print(f"MongoDB Atlas initialized: {db_name}")
            return True
            
        except Exception as e:
            print(f"MongoDB Atlas initialization failed: {str(e)}")
            self.enabled = False
            return False
    
    def _ensure_pinecone_index(self):
        """Ensure Pinecone index exists."""
        try:
            from pinecone import ServerlessSpec
            
            existing_indexes = [idx.name for idx in self.client.list_indexes()]
            
            if self.index_name not in existing_indexes:
                region = get_env("PINECONE_ENVIRONMENT", "us-east-1")
                if "-gcp" in region or "-aws" in region:
                    region = region.split("-")[0] + "-" + region.split("-")[1]
                
                self.client.create_index(
                    name=self.index_name,
                    dimension=384,  # Standard embedding dimension
                    metric="cosine",
                    spec=ServerlessSpec(
                        cloud="aws",
                        region=region
                    )
                )
                print(f"Created Pinecone index: {self.index_name}")
        except Exception as e:
            print(f"Pinecone index check/create error: {str(e)}")
    
    async def upsert_embedding(
        self,
        doc_id: str,
        chunk_id: str,
        vector: List[float],
        metadata: Dict[str, Any]
    ) -> bool:
        """Upsert an embedding into the vector database."""
        if not self.enabled:
            return False
        
        try:
            if self.db_type == "pinecone":
                return await self._upsert_pinecone(doc_id, chunk_id, vector, metadata)
            elif self.db_type == "mongodb":
                return await self._upsert_mongodb(doc_id, chunk_id, vector, metadata)
            else:
                return False
        except Exception as e:
            print(f"Vector upsert error: {str(e)}")
            return False
    
    async def _upsert_pinecone(
        self,
        doc_id: str,
        chunk_id: str,
        vector: List[float],
        metadata: Dict[str, Any]
    ) -> bool:
        """Upsert to Pinecone."""
        import asyncio
        vector_data = {
            "id": chunk_id,
            "values": vector,
            "metadata": {
                "doc_id": doc_id,
                **metadata
            }
        }
        # Pinecone upsert is synchronous, run in executor
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, lambda: self.index.upsert(vectors=[vector_data]))
        return True
    
    async def _upsert_mongodb(
        self,
        doc_id: str,
        chunk_id: str,
        vector: List[float],
        metadata: Dict[str, Any]
    ) -> bool:
        """Upsert to MongoDB Atlas."""
        document = {
            "chunk_id": chunk_id,
            "doc_id": doc_id,
            "vector": vector,
            "metadata": metadata
        }
        await self.collection.update_one(
            {"chunk_id": chunk_id},
            {"$set": document},
            upsert=True
        )
        return True
    
    async def query_embeddings(
        self,
        query_vector: List[float],
        top_k: int = 5,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Query embeddings from the vector database."""
        if not self.enabled:
            return []
        
        try:
            if self.db_type == "pinecone":
                return await self._query_pinecone(query_vector, top_k, filter_metadata)
            elif self.db_type == "mongodb":
                return await self._query_mongodb(query_vector, top_k, filter_metadata)
            else:
                return []
        except Exception as e:
            print(f"Vector query error: {str(e)}")
            return []
    
    async def _query_pinecone(
        self,
        query_vector: List[float],
        top_k: int,
        filter_metadata: Optional[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Query Pinecone."""
        import asyncio
        # Pinecone query is synchronous, run in executor
        loop = asyncio.get_event_loop()
        query_response = await loop.run_in_executor(
            None,
            lambda: self.index.query(
                vector=query_vector,
                top_k=top_k,
                include_metadata=True,
                filter=filter_metadata
            )
        )
        
        results = []
        for match in query_response.matches:
            results.append({
                "chunk_id": match.id,
                "score": match.score,
                "metadata": match.metadata
            })
        
        return results
    
    async def _query_mongodb(
        self,
        query_vector: List[float],
        top_k: int,
        filter_metadata: Optional[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """Query MongoDB Atlas Vector Search."""
        # MongoDB Atlas vector search requires aggregation pipeline
        # This is a simplified version - in production, use $vectorSearch aggregation
        pipeline = []
        
        if filter_metadata:
            pipeline.append({"$match": filter_metadata})
        
        # For basic MongoDB without vector search index, return limited results
        # In production, use $vectorSearch aggregation stage
        cursor = self.collection.find(filter_metadata or {}).limit(top_k)
        results = await cursor.to_list(length=top_k)
        
        return [
            {
                "chunk_id": r.get("chunk_id"),
                "score": 0.8,  # Placeholder - use actual vector similarity in production
                "metadata": r.get("metadata", {})
            }
            for r in results
        ]


# Global instance
vector_service = VectorService()

