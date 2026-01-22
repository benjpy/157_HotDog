from PIL import Image
from ai_service import ai_service
from classic_service import classic_service
from utils import CostTracker

class HotDogLogic:
    """Business logic for coordinating recognition services."""

    @staticmethod
    def classify_image(image: Image.Image, method: str = "AI"):
        """analyze image using selected method and return structured result."""
        # Ensure latest configuration (including potential UI overrides)
        config.refresh_config()
        ai_service.reconfigure()
        
        # Select Service
        service = ai_service if method == "AI" else classic_service
        
        # Analyze
        details, tokens, duration = service.analyze_image(image)
        
        # Track session costs
        in_tokens, out_tokens = tokens
        current_cost = CostTracker.update_session_stats(in_tokens, out_tokens)
        
        # Map findings to logic result
        return {
            "success": True,
            "is_hotdog": details.get("classification") == "HOTDOG",
            "confidence": details.get("confidence", 0.0),
            "top_3": details.get("top_3", []),
            "description": details.get("description", ""),
            "duration": duration,
            "cost": current_cost,
            "method": method
        }

logic = HotDogLogic()
