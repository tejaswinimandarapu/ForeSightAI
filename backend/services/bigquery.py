"""
BigQuery service for writing metrics
"""
from google.cloud import bigquery
from typing import Optional, Dict, Any
from datetime import datetime
import json
from config import settings


class BigQueryService:
    """Service for BigQuery operations (OPTIONAL - for analytics only)."""
    
    def __init__(self):
        # Check if BigQuery is configured
        if not settings.GOOGLE_CLOUD_PROJECT or not settings.BIGQUERY_DATASET:
            self.enabled = False
            return
        
        try:
            self.client = bigquery.Client(project=settings.GOOGLE_CLOUD_PROJECT)
            self.dataset_id = settings.BIGQUERY_DATASET
            self.table_id = settings.BIGQUERY_TABLE
            self.enabled = True
            
            # Ensure dataset and table exist
            self._ensure_dataset()
            self._ensure_table()
        except Exception as e:
            # BigQuery not available, disable it
            print(f"BigQuery initialization failed (optional service): {str(e)}")
            self.enabled = False
    
    def _ensure_dataset(self):
        """Ensure the BigQuery dataset exists."""
        try:
            dataset_ref = self.client.dataset(self.dataset_id)
            self.client.get_dataset(dataset_ref)
        except Exception:
            # Create dataset if it doesn't exist
            dataset = bigquery.Dataset(dataset_ref)
            dataset.location = "US"
            self.client.create_dataset(dataset, exists_ok=True)
    
    def _ensure_table(self):
        """Ensure the BigQuery table exists with proper schema."""
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_id)
            self.client.get_table(table_ref)
        except Exception:
            # Create table with schema
            # Using STRING for metadata to store JSON (more compatible)
            schema = [
                bigquery.SchemaField("timestamp", "TIMESTAMP", mode="REQUIRED"),
                bigquery.SchemaField("event_type", "STRING", mode="REQUIRED"),
                bigquery.SchemaField("file_id", "STRING", mode="NULLABLE"),
                bigquery.SchemaField("metadata", "STRING", mode="NULLABLE"),  # JSON stored as string
            ]
            table = bigquery.Table(table_ref, schema=schema)
            self.client.create_table(table, exists_ok=True)
            print(f"Created BigQuery table: {self.dataset_id}.{self.table_id}")
    
    async def write_upload_metric(
        self,
        file_id: str,
        filename: str,
        file_size: int,
        chunk_count: int,
        timestamp: str
    ):
        """Write upload metric to BigQuery (optional - fails silently if not configured)."""
        if not self.enabled:
            return  # BigQuery not configured, skip silently
        
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_id)
            
            # Convert ISO timestamp string to proper format for BigQuery
            # BigQuery expects TIMESTAMP in format: YYYY-MM-DD HH:MM:SS[.SSSSSS]
            try:
                if 'T' in timestamp:
                    # ISO format: 2024-01-01T12:00:00Z
                    dt_str = timestamp.replace('T', ' ').replace('Z', '').split('.')[0]
                else:
                    dt_str = timestamp.split('.')[0]
            except:
                dt = datetime.utcnow()
                dt_str = dt.strftime('%Y-%m-%d %H:%M:%S')
            
            row = {
                "timestamp": dt_str,
                "event_type": "file_upload",
                "file_id": file_id,
                "metadata": json.dumps({
                    "filename": filename,
                    "file_size": file_size,
                    "chunk_count": chunk_count
                })
            }
            
            errors = self.client.insert_rows_json(table_ref, [row])
            if errors:
                print(f"BigQuery insert errors: {errors}")
                
        except Exception as e:
            # Log error but don't fail the request
            print(f"BigQuery write error (upload metric): {str(e)}")
    
    async def write_analysis_metric(
        self,
        file_id: str,
        analysis_type: str,
        timestamp: str
    ):
        """Write analysis metric to BigQuery (optional - fails silently if not configured)."""
        if not self.enabled:
            return  # BigQuery not configured, skip silently
        
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_id)
            
            # Convert ISO timestamp string to proper format for BigQuery
            # BigQuery expects TIMESTAMP in format: YYYY-MM-DD HH:MM:SS[.SSSSSS]
            try:
                if 'T' in timestamp:
                    # ISO format: 2024-01-01T12:00:00Z
                    dt_str = timestamp.replace('T', ' ').replace('Z', '').split('.')[0]
                else:
                    dt_str = timestamp.split('.')[0]
            except:
                dt = datetime.utcnow()
                dt_str = dt.strftime('%Y-%m-%d %H:%M:%S')
            
            row = {
                "timestamp": dt_str,
                "event_type": "analysis",
                "file_id": file_id,
                "metadata": json.dumps({
                    "analysis_type": analysis_type
                })
            }
            
            errors = self.client.insert_rows_json(table_ref, [row])
            if errors:
                print(f"BigQuery insert errors: {errors}")
                
        except Exception as e:
            print(f"BigQuery write error (analysis metric): {str(e)}")
    
    async def write_prediction_metric(
        self,
        file_id: str,
        risk_score: float,
        time_to_failure: str,
        confidence: float,
        timestamp: str
    ):
        """Write prediction metric to BigQuery (optional - fails silently if not configured)."""
        if not self.enabled:
            return  # BigQuery not configured, skip silently
        
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_id)
            
            # Convert ISO timestamp string to proper format for BigQuery
            # BigQuery expects TIMESTAMP in format: YYYY-MM-DD HH:MM:SS[.SSSSSS]
            try:
                if 'T' in timestamp:
                    # ISO format: 2024-01-01T12:00:00Z
                    dt_str = timestamp.replace('T', ' ').replace('Z', '').split('.')[0]
                else:
                    dt_str = timestamp.split('.')[0]
            except:
                dt = datetime.utcnow()
                dt_str = dt.strftime('%Y-%m-%d %H:%M:%S')
            
            row = {
                "timestamp": dt_str,
                "event_type": "prediction",
                "file_id": file_id,
                "metadata": json.dumps({
                    "risk_score": risk_score,
                    "time_to_failure": time_to_failure,
                    "confidence": confidence
                })
            }
            
            errors = self.client.insert_rows_json(table_ref, [row])
            if errors:
                print(f"BigQuery insert errors: {errors}")
                
        except Exception as e:
            print(f"BigQuery write error (prediction metric): {str(e)}")

