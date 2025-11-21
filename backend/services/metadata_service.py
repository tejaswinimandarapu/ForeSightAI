"""Metadata service for document information."""
from typing import Dict, Any, Optional, List
from datetime import datetime
from utils.env import get_env
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
import json


class MetadataService:
    """Service for metadata operations."""
    
    def __init__(self):
        self.client = None
        self.db = None
        self.collection = None
        self.enabled = False
    
    def init_metadata_store(self) -> bool:
        """Initialize metadata store (MongoDB or Firestore)."""
        # Try MONGODB_URI first (from config), then METADATA_DB_URI (legacy)
        mongodb_uri = get_env("MONGODB_URI") or get_env("METADATA_DB_URI")
        
        if mongodb_uri:
            return self._init_mongodb(mongodb_uri)
        else:
            print("No metadata database configured (MONGODB_URI)")
            return False
    
    def _init_mongodb(self, uri: str) -> bool:
        """Initialize MongoDB for metadata."""
        try:
            self.client = AsyncIOMotorClient(uri)
            db_name = get_env("METADATA_DB_NAME", "failure_copilot")
            self.db = self.client[db_name]
            self.collection = self.db["metadata"]
            self.enabled = True
            
            # Create indexes
            self._create_indexes()
            
            print(f"Metadata store initialized: {db_name}")
            return True
            
        except Exception as e:
            print(f"MongoDB metadata initialization failed: {str(e)}")
            self.enabled = False
            return False
    
    def _create_indexes(self):
        """Create indexes for metadata collection."""
        try:
            # Create indexes synchronously as fallback
            mongodb_uri = get_env("MONGODB_URI") or get_env("METADATA_DB_URI")
            sync_client = MongoClient(mongodb_uri)
            db_name = get_env("METADATA_DB_NAME", "failure_copilot")
            sync_db = sync_client[db_name]
            sync_collection = sync_db["metadata"]
            sync_collection.create_index("doc_id", unique=True)
            sync_collection.create_index("user_id")
            sync_collection.create_index("upload_time")
        except Exception as e:
            print(f"Index creation error (will retry async): {str(e)}")
    
    async def _create_indexes_async(self):
        """Create indexes asynchronously."""
        await self.collection.create_index("doc_id", unique=True)
        await self.collection.create_index("user_id")
        await self.collection.create_index("upload_time")
    
    async def save_metadata(self, document_info: Dict[str, Any]) -> bool:
        """Save document metadata."""
        if not self.enabled:
            return False
        
        try:
            # Ensure required fields
            if "doc_id" not in document_info:
                raise ValueError("doc_id is required")
            
            # Add timestamp if not present
            if "upload_time" not in document_info:
                document_info["upload_time"] = datetime.utcnow().isoformat() + "Z"
            
            # Ensure processed is boolean
            if "processed" not in document_info:
                document_info["processed"] = False
            
            # Upsert document
            await self.collection.update_one(
                {"doc_id": document_info["doc_id"]},
                {"$set": document_info},
                upsert=True
            )
            
            return True
            
        except Exception as e:
            print(f"Metadata save error: {str(e)}")
            return False
    
    async def get_metadata(self, doc_id: str) -> Optional[Dict[str, Any]]:
        """Get metadata for a document."""
        if not self.enabled:
            return None
        
        try:
            result = await self.collection.find_one({"doc_id": doc_id})
            if result:
                # Convert ObjectId to string if present
                if "_id" in result:
                    result["_id"] = str(result["_id"])
            return result
            
        except Exception as e:
            print(f"Metadata get error: {str(e)}")
            return None
    
    async def list_documents(self, user_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """List all documents, optionally filtered by user_id."""
        if not self.enabled:
            return []
        
        try:
            query = {}
            if user_id:
                query["user_id"] = user_id
            
            cursor = self.collection.find(query)
            results = await cursor.to_list(length=None)
            
            # Convert ObjectId to string
            for result in results:
                if "_id" in result:
                    result["_id"] = str(result["_id"])
            
            return results
            
        except Exception as e:
            print(f"Metadata list error: {str(e)}")
            return []
    
    async def update_metadata(self, doc_id: str, updates: Dict[str, Any]) -> bool:
        """Update metadata for a document."""
        if not self.enabled:
            return False
        
        try:
            result = await self.collection.update_one(
                {"doc_id": doc_id},
                {"$set": updates}
            )
            return result.modified_count > 0
            
        except Exception as e:
            print(f"Metadata update error: {str(e)}")
            return False
    
    async def delete_metadata(self, doc_id: str) -> bool:
        """Delete metadata for a document."""
        if not self.enabled:
            return False
        
        try:
            result = await self.collection.delete_one({"doc_id": doc_id})
            return result.deleted_count > 0
            
        except Exception as e:
            print(f"Metadata delete error: {str(e)}")
            return False


# Global instance
metadata_service = MetadataService()

