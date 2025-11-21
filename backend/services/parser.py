"""
File parser service for various log formats
"""
import json
import csv
import re
from typing import Dict, List, Any, Optional
from io import StringIO


class FileParser:
    """Parse various file formats (CSV, JSON, logs, etc.)"""
    
    def parse(self, content: str, filename: str) -> Dict[str, Any]:
        """
        Parse file content and return structured data.
        
        Returns:
        - format: Detected format (csv, json, log, text)
        - records: Parsed records
        - metadata: File metadata
        """
        filename_lower = filename.lower()
        
        # Detect format
        if filename_lower.endswith('.csv'):
            return self._parse_csv(content, filename)
        elif filename_lower.endswith('.json'):
            return self._parse_json(content, filename)
        elif filename_lower.endswith(('.log', '.txt')):
            return self._parse_log(content, filename)
        else:
            return self._parse_text(content, filename)
    
    def _parse_csv(self, content: str, filename: str) -> Dict[str, Any]:
        """Parse CSV content."""
        try:
            reader = csv.DictReader(StringIO(content))
            records = list(reader)
            
            return {
                "format": "csv",
                "records": records,
                "record_count": len(records),
                "columns": list(records[0].keys()) if records else [],
                "metadata": {
                    "filename": filename,
                    "type": "csv"
                }
            }
        except Exception as e:
            return {
                "format": "csv",
                "records": [],
                "error": str(e),
                "metadata": {"filename": filename}
            }
    
    def _parse_json(self, content: str, filename: str) -> Dict[str, Any]:
        """Parse JSON content."""
        try:
            data = json.loads(content)
            
            # Handle both arrays and objects
            if isinstance(data, list):
                records = data
            elif isinstance(data, dict):
                records = [data]
            else:
                records = [{"value": data}]
            
            return {
                "format": "json",
                "records": records,
                "record_count": len(records),
                "metadata": {
                    "filename": filename,
                    "type": "json"
                }
            }
        except Exception as e:
            return {
                "format": "json",
                "records": [],
                "error": str(e),
                "metadata": {"filename": filename}
            }
    
    def _parse_log(self, content: str, filename: str) -> Dict[str, Any]:
        """Parse log file content."""
        lines = content.split('\n')
        records = []
        
        # Common log patterns
        timestamp_pattern = r'\d{4}-\d{2}-\d{2}[\sT]\d{2}:\d{2}:\d{2}'
        error_pattern = r'(?i)(error|exception|fatal|critical|failed)'
        
        for i, line in enumerate(lines):
            if not line.strip():
                continue
            
            record = {
                "line_number": i + 1,
                "text": line,
                "is_error": bool(re.search(error_pattern, line)),
                "has_timestamp": bool(re.search(timestamp_pattern, line))
            }
            
            # Try to extract timestamp
            timestamp_match = re.search(timestamp_pattern, line)
            if timestamp_match:
                record["timestamp"] = timestamp_match.group()
            
            records.append(record)
        
        return {
            "format": "log",
            "records": records,
            "record_count": len(records),
            "error_count": sum(1 for r in records if r.get("is_error")),
            "metadata": {
                "filename": filename,
                "type": "log"
            }
        }
    
    def _parse_text(self, content: str, filename: str) -> Dict[str, Any]:
        """Parse plain text content."""
        lines = content.split('\n')
        
        return {
            "format": "text",
            "records": [
                {"line_number": i + 1, "text": line}
                for i, line in enumerate(lines) if line.strip()
            ],
            "record_count": len([l for l in lines if l.strip()]),
            "metadata": {
                "filename": filename,
                "type": "text"
            }
        }

