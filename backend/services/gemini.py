"""
Google Gemini API service for AI analysis
"""
import google.generativeai as genai
from typing import Optional, Dict, Any
from config import settings


class GeminiService:
    """Service for interacting with Google Gemini API."""
    
    def __init__(self):
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not set")
        
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(settings.GEMINI_MODEL)
    
    async def generate(
        self,
        prompt: str,
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None
    ) -> str:
        """
        Generate text using Gemini.
        
        Args:
            prompt: The input prompt
            temperature: Sampling temperature (0-1)
            max_tokens: Maximum tokens to generate
            
        Returns:
            Generated text
        """
        try:
            generation_config = {
                "temperature": temperature or settings.GEMINI_TEMPERATURE,
            }
            
            if max_tokens:
                generation_config["max_output_tokens"] = max_tokens
            
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            return response.text
            
        except Exception as e:
            raise Exception(f"Gemini API error: {str(e)}")
    
    async def generate_structured(
        self,
        prompt: str,
        response_format: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Generate structured response from Gemini.
        
        Args:
            prompt: The input prompt
            response_format: Schema for the expected response
            
        Returns:
            Structured response as dictionary
        """
        try:
            # Add format instruction to prompt
            format_instruction = f"\n\nPlease respond in the following JSON format: {response_format}"
            full_prompt = prompt + format_instruction
            
            response = await self.generate(full_prompt, temperature=0.2)
            
            # Try to parse JSON from response
            import json
            import re
            
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            
            return {"raw_response": response}
            
        except Exception as e:
            raise Exception(f"Structured generation error: {str(e)}")

