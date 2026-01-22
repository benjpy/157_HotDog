import google.generativeai as genai
import json
from PIL import Image
from config import config
from utils import measure_execution_time

class AIService:
    """Service for Gemini-based image recognition with dynamic key validation."""
    
    def __init__(self):
        self.reconfigure()

    def reconfigure(self):
        """Update the underlying genai configuration with the latest key."""
        if config.GEMINI_API_KEY:
            genai.configure(api_key=config.GEMINI_API_KEY)
            self.model = genai.GenerativeModel(config.DEFAULT_MODEL)
        else:
            self.model = None

    def validate_key(self, api_key: str) -> bool:
        """Perform a lightweight call to verify key validity."""
        try:
            temp_genai = genai.configure(api_key=api_key)
            # Listing models is a standard lightweight check
            for m in genai.list_models():
                return True
        except Exception:
            return False
        return False

    @measure_execution_time
    def analyze_image(self, image: Image.Image):
        """Analyze image via Gemini and extract JSON-structured detailed results."""
        if not self.model:
            return {
                "classification": "NOT_HOTDOG",
                "confidence": 0.0,
                "top_3": [],
                "description": "AI Engine is offline (Missing API Key)."
            }, (0, 0)
        prompt = (
            "Determine if the object in this image is a hotdog. "
            "Respond ONLY with a JSON object in this format:\n"
            "{\n"
            "  \"classification\": \"HOTDOG\" or \"NOT_HOTDOG\",\n"
            "  \"confidence\": float (0-100),\n"
            "  \"top_3\": [{\"label\": string, \"confidence\": float (0-100)}, ...],\n"
            "  \"description\": \"A 1-sentence description of the object.\"\n"
            "}"
        )
        
        try:
            response = self.model.generate_content([prompt, image])
            
            # Parse JSON from response
            text = response.text.strip()
            if "```json" in text:
                text = text.split("```json")[-1].split("```")[0].strip()
            elif "```" in text:
                text = text.split("```")[-1].split("```")[0].strip()
            
            details = json.loads(text)
            
            tokens = (
                response.usage_metadata.prompt_token_count,
                response.usage_metadata.candidates_token_count
            )
            return details, tokens
            
        except Exception as e:
            # Fallback for errors
            print(f"Gemini API Error: {e}")
            return {
                "classification": "NOT_HOTDOG",
                "confidence": 0.0,
                "top_3": [],
                "description": f"Analysis failed: {str(e)}"
            }, (0, 0)

ai_service = AIService()
