"""BigQuery service for logging events and predictions."""
from google.cloud import bigquery
from typing import Optional, Dict, Any
from datetime import datetime
import json
from utils.env import get_env


class BigQueryService:
    """Service for BigQuery operations."""
    
    def __init__(self):
        self.client = None
        self.project_id = None
        self.dataset_id = None
        self.table_logs = None
        self.table_predictions = None
        self.enabled = False
    
    def init_bigquery(self) -> bool:
        """Initialize BigQuery client and ensure tables exist."""
        try:
            # Try GOOGLE_CLOUD_PROJECT first (from config), then GCP_PROJECT (legacy)
            self.project_id = get_env("GOOGLE_CLOUD_PROJECT") or get_env("GCP_PROJECT")
            self.dataset_id = get_env("BIGQUERY_DATASET")
            self.table_logs = get_env("BIGQUERY_TABLE_LOGS")
            self.table_predictions = get_env("BIGQUERY_TABLE_PREDICTIONS")
            
            if not all([self.project_id, self.dataset_id, self.table_logs, self.table_predictions]):
                print("BigQuery not fully configured, skipping initialization")
                return False
            
            self.client = bigquery.Client(project=self.project_id)
            self.enabled = True
            
            # Ensure dataset and tables exist
            self._ensure_dataset()
            self._ensure_logs_table()
            self._ensure_predictions_table()
            
            print(f"BigQuery initialized: {self.project_id}.{self.dataset_id}")
            return True
            
        except Exception as e:
            print(f"BigQuery initialization failed: {str(e)}")
            self.enabled = False
            return False
    
    def _ensure_dataset(self):
        """Ensure the BigQuery dataset exists."""
        try:
            dataset_ref = self.client.dataset(self.dataset_id)
            self.client.get_dataset(dataset_ref)
        except Exception:
            dataset = bigquery.Dataset(dataset_ref)
            dataset.location = "US"
            self.client.create_dataset(dataset, exists_ok=True)
            print(f"Created BigQuery dataset: {self.dataset_id}")
    
    def _ensure_logs_table(self):
        """Ensure the logs table exists."""
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_logs)
            self.client.get_table(table_ref)
        except Exception:
            schema = [
                bigquery.SchemaField("timestamp", "TIMESTAMP", mode="REQUIRED"),
                bigquery.SchemaField("user_id", "STRING", mode="REQUIRED"),
                bigquery.SchemaField("action", "STRING", mode="REQUIRED"),
                bigquery.SchemaField("metadata", "STRING", mode="NULLABLE"),
            ]
            table = bigquery.Table(table_ref, schema=schema)
            self.client.create_table(table, exists_ok=True)
            print(f"Created BigQuery table: {self.table_logs}")
    
    def _ensure_predictions_table(self):
        """Ensure the predictions table exists."""
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_predictions)
            self.client.get_table(table_ref)
        except Exception:
            schema = [
                bigquery.SchemaField("timestamp", "TIMESTAMP", mode="REQUIRED"),
                bigquery.SchemaField("prediction_score", "FLOAT", mode="REQUIRED"),
                bigquery.SchemaField("anomaly_score", "FLOAT", mode="REQUIRED"),
            ]
            table = bigquery.Table(table_ref, schema=schema)
            self.client.create_table(table, exists_ok=True)
            print(f"Created BigQuery table: {self.table_predictions}")
    
    def log_event(self, user_id: str, action: str, metadata: Optional[Dict[str, Any]] = None) -> bool:
        """Log an event to BigQuery."""
        if not self.enabled:
            return False
        
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_logs)
            
            timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
            
            row = {
                "timestamp": timestamp,
                "user_id": user_id,
                "action": action,
                "metadata": json.dumps(metadata) if metadata else None,
            }
            
            errors = self.client.insert_rows_json(table_ref, [row])
            if errors:
                print(f"BigQuery insert errors: {errors}")
                return False
            
            return True
            
        except Exception as e:
            print(f"BigQuery log_event error: {str(e)}")
            return False
    
    def write_prediction(self, timestamp: str, prediction_score: float, anomaly_score: float) -> bool:
        """Write a prediction to BigQuery."""
        if not self.enabled:
            return False
        
        try:
            table_ref = self.client.dataset(self.dataset_id).table(self.table_predictions)
            
            # Convert timestamp to BigQuery format
            if 'T' in timestamp:
                dt_str = timestamp.replace('T', ' ').replace('Z', '').split('.')[0]
            else:
                dt_str = timestamp.split('.')[0]
            
            row = {
                "timestamp": dt_str,
                "prediction_score": prediction_score,
                "anomaly_score": anomaly_score,
            }
            
            errors = self.client.insert_rows_json(table_ref, [row])
            if errors:
                print(f"BigQuery insert errors: {errors}")
                return False
            
            return True
            
        except Exception as e:
            print(f"BigQuery write_prediction error: {str(e)}")
            return False


# Global instance
bigquery_service = BigQueryService()

