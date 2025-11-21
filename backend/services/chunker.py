"""
Text chunking service for splitting large texts into manageable chunks
"""
from typing import List
from config import settings


class TextChunker:
    """Chunk text into smaller pieces with overlap for context preservation."""
    
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        self.chunk_size = chunk_size or settings.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.CHUNK_OVERLAP
    
    def chunk_text(self, text: str) -> List[str]:
        """
        Split text into chunks with overlap.
        
        Args:
            text: The text to chunk
            
        Returns:
            List of text chunks
        """
        if not text:
            return []
        
        chunks = []
        start = 0
        text_length = len(text)
        
        while start < text_length:
            # Calculate end position
            end = start + self.chunk_size
            
            # Extract chunk
            chunk = text[start:end]
            
            # Try to break at sentence or word boundary
            if end < text_length:
                # Look for sentence boundary
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                
                # Use the later boundary
                boundary = max(last_period, last_newline)
                
                if boundary > self.chunk_size * 0.5:  # Only if boundary is in second half
                    chunk = chunk[:boundary + 1]
                    end = start + boundary + 1
            
            chunks.append(chunk.strip())
            
            # Move start position with overlap
            start = end - self.chunk_overlap
            
            # Prevent infinite loop
            if start >= end:
                start = end
        
        return [chunk for chunk in chunks if chunk]  # Remove empty chunks

