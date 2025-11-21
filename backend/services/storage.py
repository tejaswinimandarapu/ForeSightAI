"""
Google Cloud Storage service for file uploads - REQUIRED
"""
import os
from typing import Optional
from config import settings

# Try to import Google Cloud Storage (optional)
try:
    from google.cloud import storage
    from google.cloud.exceptions import GoogleCloudError
    from google.oauth2 import service_account
    GCS_AVAILABLE = True
except ImportError:
    GCS_AVAILABLE = False
    storage = None
    GoogleCloudError = Exception
    service_account = None


class CloudStorageService:
    """Google Cloud Storage service - REQUIRED for file uploads."""
    
    def __init__(self):
        # Validate required configuration
        if not settings.GOOGLE_CLOUD_PROJECT:
            raise ValueError(
                "GOOGLE_CLOUD_PROJECT is required for Cloud Storage. "
                "Please set it in your .env file. "
                "See: https://cloud.google.com/docs/authentication/external/set-up-adc"
            )
        if not settings.GCS_BUCKET_NAME:
            raise ValueError(
                "GCS_BUCKET_NAME is required for Cloud Storage. "
                "Please set it in your .env file. "
                "Create a bucket at: https://console.cloud.google.com/storage"
            )
        
        if not GCS_AVAILABLE:
            raise ImportError(
                "Google Cloud Storage library is not installed. "
                "Please install it with: pip install google-cloud-storage"
            )
        
        self.use_gcs = False
        self.client = None
        self.bucket_name = settings.GCS_BUCKET_NAME
        
        # Initialize GCS client with credentials
        try:
            # Initialize GCS client with credentials if provided
            if settings.GOOGLE_APPLICATION_CREDENTIALS:
                # Use service account credentials from file
                if not os.path.exists(settings.GOOGLE_APPLICATION_CREDENTIALS):
                    raise FileNotFoundError(
                        f"Service account key file not found: {settings.GOOGLE_APPLICATION_CREDENTIALS}\n"
                        "Please check the path in GOOGLE_APPLICATION_CREDENTIALS environment variable."
                    )
                credentials = service_account.Credentials.from_service_account_file(
                    settings.GOOGLE_APPLICATION_CREDENTIALS
                )
                self.client = storage.Client(
                    project=settings.GOOGLE_CLOUD_PROJECT,
                    credentials=credentials
                )
                # Set GCS as enabled (we'll test on first use)
                self.use_gcs = True
                print(f"Using Google Cloud Storage with service account: {settings.GCS_BUCKET_NAME}")
            else:
                # Try to use Application Default Credentials (ADC)
                # This will work if gcloud auth application-default login was run
                # or if running on GCP with default service account
                try:
                    self.client = storage.Client(project=settings.GOOGLE_CLOUD_PROJECT)
                    # Set GCS as enabled (we'll test on first use)
                    self.use_gcs = True
                    print(f"Using Google Cloud Storage with Application Default Credentials: {settings.GCS_BUCKET_NAME}")
                except Exception as e:
                    error_msg = str(e)
                    if "default credentials were not found" in error_msg.lower():
                        raise ValueError(
                            "Google Cloud credentials not found. Please set up Application Default Credentials:\n\n"
                            "Option 1: Set GOOGLE_APPLICATION_CREDENTIALS in .env file:\n"
                            "  GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account-key.json\n\n"
                            "Option 2: Use gcloud CLI:\n"
                            "  gcloud auth application-default login\n\n"
                            "See: https://cloud.google.com/docs/authentication/external/set-up-adc"
                        ) from e
                    else:
                        raise ValueError(
                            f"Failed to initialize Google Cloud Storage client: {error_msg}\n\n"
                            "Please check:\n"
                            "1. GOOGLE_CLOUD_PROJECT is set correctly\n"
                            "2. GCS_BUCKET_NAME is set correctly\n"
                            "3. Credentials are configured (GOOGLE_APPLICATION_CREDENTIALS or ADC)"
                        ) from e
        except (ValueError, FileNotFoundError) as e:
            # Re-raise validation errors
            raise
        except Exception as e:
            raise ValueError(
                f"Failed to initialize Google Cloud Storage: {str(e)}\n\n"
                "Please ensure:\n"
                "1. GOOGLE_CLOUD_PROJECT is set in .env\n"
                "2. GCS_BUCKET_NAME is set in .env\n"
                "3. Credentials are configured (see: https://cloud.google.com/docs/authentication/external/set-up-adc)"
            ) from e
            try:
                # Initialize GCS client with credentials if provided
                if settings.GOOGLE_APPLICATION_CREDENTIALS:
                    # Use service account credentials from file
                    credentials = service_account.Credentials.from_service_account_file(
                        settings.GOOGLE_APPLICATION_CREDENTIALS
                    )
                    self.client = storage.Client(
                        project=settings.GOOGLE_CLOUD_PROJECT,
                        credentials=credentials
                    )
                    # Set GCS as enabled (we'll test on first use)
                    # Don't test bucket access here to avoid unnecessary API calls
                    self.use_gcs = True
                    self.bucket_name = settings.GCS_BUCKET_NAME
                    print(f"Using Google Cloud Storage: {settings.GCS_BUCKET_NAME}")
                else:
                    # Try to use Application Default Credentials (ADC)
                    # This will work if gcloud auth application-default login was run
                    # or if running on GCP with default service account
                    try:
                        self.client = storage.Client(project=settings.GOOGLE_CLOUD_PROJECT)
                        # Set GCS as enabled (we'll test on first use)
                        # Don't test bucket access here to avoid unnecessary API calls
                        self.use_gcs = True
                        self.bucket_name = settings.GCS_BUCKET_NAME
                        print(f"Using Google Cloud Storage: {settings.GCS_BUCKET_NAME}")
                    except Exception as e:
                        print(f"GCS client initialization failed, falling back to local storage: {str(e)}")
                        self.use_gcs = False
            except Exception as e:
                print(f"Failed to initialize GCS, falling back to local storage: {str(e)}")
                self.use_gcs = False
        
    
    async def upload_file(
        self,
        bucket_name: str,
        blob_name: str,
        content: bytes,
        content_type: Optional[str] = None
    ) -> str:
        """
        Upload a file to Google Cloud Storage.
        
        Returns the public URL or gs:// path of the uploaded file.
        """
        if not self.use_gcs or not self.client:
            raise RuntimeError(
                "Google Cloud Storage is not properly initialized. "
                "Please check your configuration and credentials."
            )
        
        try:
            bucket = self.client.bucket(bucket_name)
            blob = bucket.blob(blob_name)
            
            blob.upload_from_string(
                content,
                content_type=content_type
            )
            
            return blob.public_url or f"gs://{bucket_name}/{blob_name}"
            
        except Exception as e:
            error_msg = str(e)
            if "credentials" in error_msg.lower() or "authentication" in error_msg.lower():
                raise Exception(
                    f"Google Cloud Storage authentication failed: {error_msg}\n\n"
                    "Please set up credentials:\n"
                    "1. Set GOOGLE_APPLICATION_CREDENTIALS in .env to point to service account JSON key\n"
                    "2. Or run: gcloud auth application-default login\n"
                    "See: https://cloud.google.com/docs/authentication/external/set-up-adc"
                ) from e
            elif "bucket" in error_msg.lower() or "not found" in error_msg.lower():
                raise Exception(
                    f"Google Cloud Storage bucket error: {error_msg}\n\n"
                    f"Please ensure:\n"
                    f"1. Bucket '{bucket_name}' exists in project '{settings.GOOGLE_CLOUD_PROJECT}'\n"
                    f"2. Service account has Storage Object Creator permission\n"
                    f"3. Bucket name is correct in GCS_BUCKET_NAME"
                ) from e
            else:
                raise Exception(f"Failed to upload to Google Cloud Storage: {error_msg}") from e
    
    async def download_file(self, bucket_name: str, blob_name: str) -> bytes:
        """Download a file from Google Cloud Storage."""
        if not self.use_gcs or not self.client:
            raise RuntimeError("Google Cloud Storage is not properly initialized.")
        
        try:
            bucket = self.client.bucket(bucket_name)
            blob = bucket.blob(blob_name)
            return blob.download_as_bytes()
        except Exception as e:
            raise Exception(f"Failed to download from Cloud Storage: {str(e)}")
    
    async def delete_file(self, bucket_name: str, blob_name: str) -> bool:
        """Delete a file from Google Cloud Storage."""
        if not self.use_gcs or not self.client:
            raise RuntimeError("Google Cloud Storage is not properly initialized.")
        
        try:
            bucket = self.client.bucket(bucket_name)
            blob = bucket.blob(blob_name)
            blob.delete()
            return True
        except Exception as e:
            raise Exception(f"Failed to delete from Cloud Storage: {str(e)}")

