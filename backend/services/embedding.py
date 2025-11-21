"""
Embedding generation service using Gemini or other embedding models
"""
from typing import List
import google.generativeai as genai
from config import settings


class EmbeddingService:
    """Service for generating text embeddings."""
    
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not set")
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        # Use Gemini embedding model
        # Note: Gemini may not have a dedicated embedding model, 
        # so we might need to use an alternative like Vertex AI embeddings
        # or use a different service
    
    async def generate_embedding(self, text: str) -> List[float]:
        """
        Generate embedding vector for text.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector as list of floats
        """
        try:
            # For now, using a simple approach
            # In production, use Vertex AI Embeddings or another service
            # This is a placeholder - you'll need to implement actual embedding
            
            # Option 1: Use Vertex AI Embeddings API
            # Option 2: Use OpenAI embeddings
            # Option 3: Use sentence-transformers locally
            
            # Placeholder: return a dummy embedding
            # Replace this with actual embedding generation
            import hashlib
            import struct
            
            # Simple hash-based embedding (not recommended for production)
            # Replace with actual embedding model
            hash_obj = hashlib.sha256(text.encode())
            hash_bytes = hash_obj.digest()
            
            # Convert to 384-dim vector (common embedding size)
            embedding = []
            for i in range(0, min(len(hash_bytes), 384), 4):
                if i + 4 <= len(hash_bytes):
                    val = struct.unpack('>I', hash_bytes[i:i+4])[0]
                    embedding.append((val % 10000) / 10000.0 - 0.5)
            
            # Pad to 384 dimensions
            while len(embedding) < 384:
                embedding.append(0.0)
            
            return embedding[:384]
            
        except Exception as e:
            raise Exception(f"Embedding generation error: {str(e)}")
    
    async def generate_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts."""
        return [await self.generate_embedding(text) for text in texts]

