"""
Predict endpoint: Risk score + time-to-failure estimate
"""
from fastapi import APIRouter, HTTPException, Body
from fastapi.responses import JSONResponse
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime, timedelta

from services.gemini import GeminiService
from services.bigquery import BigQueryService
from config import settings

router = APIRouter()


class PredictRequest(BaseModel):
    file_id: str
    analysis_data: Optional[Dict[str, Any]] = None
    historical_data: Optional[List[Dict[str, Any]]] = None
    system_metrics: Optional[Dict[str, Any]] = None


@router.post("/predict")
async def predict_failure(request: PredictRequest):
    """
    Predict risk score and time-to-failure based on log analysis.
    
    Returns:
    - risk_score: 0-100 risk assessment
    - time_to_failure: Estimated time until failure (if applicable)
    - confidence: Confidence level of prediction
    - factors: Key contributing factors
    - recommendations: Actionable recommendations
    """
    try:
        gemini_service = GeminiService()
        
        # Prepare prediction prompt
        prompt = f"""
        Analyze the following data and provide failure predictions:
        
        1. Risk Score (0-100): Assess the overall risk of system failure
        2. Time to Failure: Estimate when a failure might occur (if applicable)
        3. Confidence Level: How confident you are in the prediction
        4. Contributing Factors: Key factors increasing/decreasing risk
        5. Recommendations: Actionable steps to mitigate risk
        
        Current Analysis Data:
        {request.analysis_data or "No analysis data provided"}
        
        Historical Data:
        {request.historical_data or "No historical data provided"}
        
        System Metrics:
        {request.system_metrics or "No system metrics provided"}
        
        Provide your response in a structured JSON format with:
        - risk_score: number (0-100)
        - time_to_failure: string (e.g., "2 hours", "1 day", "N/A")
        - confidence: number (0-100)
        - factors: array of strings
        - recommendations: array of strings
        - reasoning: string explaining the prediction
        """
        
        prediction_text = await gemini_service.generate(
            prompt=prompt,
            temperature=0.2
        )
        
        # Parse the response (Gemini should return structured data)
        # In production, you might want to use JSON mode or parse more carefully
        import json
        import re
        
        # Try to extract JSON from the response
        json_match = re.search(r'\{.*\}', prediction_text, re.DOTALL)
        if json_match:
            try:
                prediction_data = json.loads(json_match.group())
            except:
                prediction_data = {
                    "raw_response": prediction_text,
                    "risk_score": 50,  # Default fallback
                    "time_to_failure": "Unknown",
                    "confidence": 50
                }
        else:
            # Fallback parsing
            prediction_data = {
                "raw_response": prediction_text,
                "risk_score": 50,
                "time_to_failure": "Unknown",
                "confidence": 50
            }
        
        # Calculate time-to-failure estimate (if provided)
        time_to_failure = prediction_data.get("time_to_failure", "Unknown")
        estimated_datetime = None
        
        if time_to_failure and time_to_failure != "N/A" and time_to_failure != "Unknown":
            # Simple parsing (in production, use more robust parsing)
            try:
                if "hour" in time_to_failure.lower():
                    hours = int(re.search(r'\d+', time_to_failure).group())
                    estimated_datetime = (datetime.utcnow() + timedelta(hours=hours)).isoformat()
                elif "day" in time_to_failure.lower():
                    days = int(re.search(r'\d+', time_to_failure).group())
                    estimated_datetime = (datetime.utcnow() + timedelta(days=days)).isoformat()
            except:
                pass
        
        # Prepare response
        result = {
            "file_id": request.file_id,
            "risk_score": prediction_data.get("risk_score", 50),
            "time_to_failure": time_to_failure,
            "estimated_failure_datetime": estimated_datetime,
            "confidence": prediction_data.get("confidence", 50),
            "factors": prediction_data.get("factors", []),
            "recommendations": prediction_data.get("recommendations", []),
            "reasoning": prediction_data.get("reasoning", prediction_text),
            "timestamp": datetime.utcnow().isoformat()
        }
        
        # Write to BigQuery
        bigquery_service = BigQueryService()
        await bigquery_service.write_prediction_metric(
            file_id=request.file_id,
            risk_score=result["risk_score"],
            time_to_failure=time_to_failure,
            confidence=result["confidence"],
            timestamp=result["timestamp"]
        )
        
        return JSONResponse(content=result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )

