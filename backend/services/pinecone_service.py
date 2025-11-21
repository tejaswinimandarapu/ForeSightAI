"""
Pinecone service for vector storage and retrieval
"""
from pinecone import Pinecone, ServerlessSpec
from typing import List, Dict, Any, Optional
from config import settings
from services.embedding import EmbeddingService


class PineconeService:
    """Service for Pinecone vector database operations."""
    
    def __init__(self):
        if not settings.PINECONE_API_KEY:
            raise ValueError("PINECONE_API_KEY is not set")
        
        self.pc = Pinecone(api_key=settings.PINECONE_API_KEY)
        self.index_name = settings.PINECONE_INDEX_NAME
        self.embedding_service = EmbeddingService()
        
        # Initialize or get index
        self._ensure_index()
    
    def _ensure_index(self):
        """Ensure the Pinecone index exists."""
        try:
            # Check if index exists
            existing_indexes = [idx.name for idx in self.pc.list_indexes()]
            
            if self.index_name not in existing_indexes:
                # Create index if it doesn't exist
                # Use serverless spec (newer Pinecone)
                region = settings.PINECONE_ENVIRONMENT or "us-east-1"
                # Extract region from environment if it's in format like "us-east1-gcp"
                if "-gcp" in region or "-aws" in region:
                    region = region.split("-")[0] + "-" + region.split("-")[1]
                
                self.pc.create_index(
                    name=self.index_name,
                    dimension=384,  # Match embedding dimension
                    metric="cosine",
                    spec=ServerlessSpec(
                        cloud="aws",  # or "gcp" based on your preference
                        region=region
                    )
                )
                print(f"Created Pinecone index: {self.index_name}")
        except Exception as e:
            # Index might already exist or other error
            print(f"Index check/create error (this is usually OK): {str(e)}")
        
        self.index = self.pc.Index(self.index_name)
    
    async def upsert_embeddings(
        self,
        file_id: str,
        embeddings: List[Dict[str, Any]]
    ) -> int:
        """
        Upsert embeddings into Pinecone.
        
        Args:
            file_id: File identifier
            embeddings: List of embedding documents
            
        Returns:
            Number of vectors upserted
        """
        try:
            vectors = []
            for emb in embeddings:
                vector = {
                    "id": emb.get("chunk_id"),
                    "values": emb.get("embedding"),
                    "metadata": {
                        "file_id": file_id,
                        "text": emb.get("text", "")[:1000],  # Limit text length
                        **emb.get("metadata", {})
                    }
                }
                vectors.append(vector)
            
            self.index.upsert(vectors=vectors)
            return len(vectors)
            
        except Exception as e:
            raise Exception(f"Pinecone upsert error: {str(e)}")
    
    async def query(
        self,
        query: str,
        file_id: Optional[str] = None,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Query Pinecone for similar vectors.
        
        Args:
            query: Query text
            file_id: Optional file filter
            top_k: Number of results
            
        Returns:
            List of similar documents
        """
        try:
            # Generate embedding for query
            query_embedding = await self.embedding_service.generate_embedding(query)
            
            # Build filter
            filter_dict = {}
            if file_id:
                filter_dict["file_id"] = file_id
            
            # Query Pinecone
            query_response = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                include_metadata=True,
                filter=filter_dict if filter_dict else None
            )
            
            # Format results
            results = []
            for match in query_response.matches:
                results.append({
                    "chunk_id": match.id,
                    "text": match.metadata.get("text", ""),
                    "score": match.score,
                    "metadata": match.metadata
                })
            
            return results
            
        except Exception as e:
            raise Exception(f"Pinecone query error: {str(e)}")
    
    async def delete_file_vectors(self, file_id: str) -> bool:
        """Delete all vectors for a file."""
        try:
            # Delete by metadata filter
            self.index.delete(filter={"file_id": file_id})
            return True
        except Exception as e:
            raise Exception(f"Pinecone delete error: {str(e)}")

