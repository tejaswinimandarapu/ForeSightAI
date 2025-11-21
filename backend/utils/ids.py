"""Unique ID generator."""
import uuid
from datetime import datetime


def generate_doc_id() -> str:
    """Generate a unique document ID."""
    return f"doc_{uuid.uuid4().hex[:16]}"


def generate_chunk_id(doc_id: str, chunk_index: int) -> str:
    """Generate a unique chunk ID."""
    return f"{doc_id}_chunk_{chunk_index}"


def generate_user_id() -> str:
    """Generate a unique user ID."""
    return f"user_{uuid.uuid4().hex[:16]}"


def generate_timestamp() -> str:
    """Generate ISO format timestamp."""
    return datetime.utcnow().isoformat() + "Z"

