"""
Analyze endpoint: Use Gemini for anomaly detection, failure prediction, 
root cause analysis, and recovery steps
"""
from fastapi import APIRouter, HTTPException, Body
from fastapi.responses import JSONResponse
from typing import List, Optional, Dict, Any
from pydantic import BaseModel
from datetime import datetime

from services.gemini import GeminiService
from services.bigquery import BigQueryService
from config import settings

router = APIRouter()


class AnalyzeRequest(BaseModel):
    file_id: str
    chunks: Optional[List[str]] = None
    context: Optional[Dict[str, Any]] = None
    focus_areas: Optional[List[str]] = None  # e.g., ["anomaly", "failure", "root_cause"]


@router.post("/analyze")
async def analyze_logs(request: AnalyzeRequest):
    """
    Analyze logs using Gemini AI for:
    - Anomaly detection
    - Failure prediction
    - Root cause analysis
    - Fix/recovery steps
    """
    try:
        gemini_service = GeminiService()
        
        # Prepare analysis prompts
        analysis_prompts = {
            "anomaly_detection": """
            Analyze the following log data and identify anomalies:
            - Unusual patterns or spikes
            - Deviations from normal behavior
            - Error frequency changes
            - Performance degradation indicators
            
            Provide a structured analysis with:
            1. Detected anomalies (list)
            2. Severity levels (critical, high, medium, low)
            3. Timestamps and patterns
            4. Impact assessment
            """,
            
            "failure_prediction": """
            Based on the log patterns, predict potential failures:
            - Likelihood of failure (0-100%)
            - Time to potential failure (if applicable)
            - Affected systems/components
            - Warning signs and indicators
            
            Provide predictions with confidence scores.
            """,
            
            "root_cause_analysis": """
            Perform root cause analysis:
            - Identify the primary root cause
            - Contributing factors
            - Causal chain of events
            - System dependencies involved
            
            Structure the analysis with clear reasoning.
            """,
            
            "recovery_steps": """
            Provide actionable recovery steps:
            - Immediate actions (if critical)
            - Short-term fixes
            - Long-term solutions
            - Prevention strategies
            - Rollback procedures (if applicable)
            
            Prioritize steps by urgency and impact.
            """
        }
        
        # Combine chunks if provided
        content = "\n\n".join(request.chunks) if request.chunks else ""
        
        # Run all analyses
        results = {}
        
        for analysis_type, prompt in analysis_prompts.items():
            full_prompt = f"{prompt}\n\nLog Data:\n{content}"
            
            if request.context:
                full_prompt += f"\n\nAdditional Context:\n{request.context}"
            
            analysis_result = await gemini_service.generate(
                prompt=full_prompt,
                temperature=settings.GEMINI_TEMPERATURE
            )
            
            results[analysis_type] = analysis_result
        
        # Synthesize comprehensive analysis
        synthesis_prompt = f"""
        Synthesize the following analyses into a comprehensive report:
        
        Anomaly Detection: {results.get('anomaly_detection', '')}
        Failure Prediction: {results.get('failure_prediction', '')}
        Root Cause Analysis: {results.get('root_cause_analysis', '')}
        Recovery Steps: {results.get('recovery_steps', '')}
        
        Provide a unified analysis report with:
        1. Executive summary
        2. Key findings
        3. Risk assessment
        4. Recommended actions
        5. Priority matrix
        """
        
        synthesis = await gemini_service.generate(
            prompt=synthesis_prompt,
            temperature=0.2
        )
        
        # Prepare response
        analysis_result = {
            "file_id": request.file_id,
            "analyses": results,
            "synthesis": synthesis,
            "timestamp": datetime.utcnow().isoformat(),
            "model": settings.GEMINI_MODEL
        }
        
        # Write to BigQuery
        bigquery_service = BigQueryService()
        await bigquery_service.write_analysis_metric(
            file_id=request.file_id,
            analysis_type="full_analysis",
            timestamp=analysis_result["timestamp"]
        )
        
        return JSONResponse(content=analysis_result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )

