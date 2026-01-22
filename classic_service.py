from transformers import AutoImageProcessor, AutoModelForImageClassification
import torch
from PIL import Image
import numpy as np
from utils import measure_execution_time

class ClassicService:
    """Service for local image classification using MobileNetV2 via Transformers."""
    
    def __init__(self):
        # Using a standard MobileNetV2 model from Hugging Face
        # This resolves the TensorFlow mutex crash on macOS ARM while fulfilling the ImageNet requirement
        self.model_name = "google/mobilenet_v2_1.0_224"
        self.processor = AutoImageProcessor.from_pretrained(self.model_name)
        self.model = AutoModelForImageClassification.from_pretrained(self.model_name)

    @measure_execution_time
    def analyze_image(self, image: Image.Image):
        """Analyze image and return structured results with Top-3 predictions."""
        # Preprocess: RGB and resizing
        img = image.convert("RGB")
        
        inputs = self.processor(images=img, return_tensors="pt")
        
        with torch.no_grad():
            outputs = self.model(**inputs)
            logits = outputs.logits
            
        # Get Top 3 probabilities
        probs = torch.nn.functional.softmax(logits, dim=-1)
        top_v, top_i = torch.topk(probs, 3)
        
        top_3 = []
        is_hotdog = False
        
        for i in range(3):
            label = self.model.config.id2label[top_i[0][i].item()]
            conf = float(top_v[0][i].item()) * 100
            
            # Clean label (ImageNet labels often have commas)
            clean_label = label.split(",")[0].replace("_", " ")
            top_3.append({
                "label": clean_label,
                "confidence": conf
            })
            
            # Check for hotdog in top labels
            if "hotdog" in label.lower() or "hot dog" in label.lower():
                is_hotdog = True

        primary_label = top_3[0]["label"]
        primary_confidence = top_3[0]["confidence"]
        
        # Consistent with AI service logic
        result_text = "HOTDOG" if is_hotdog else "NOT_HOTDOG"
        description = f"Local model identifies this as a {primary_label}."
        
        details = {
            "classification": result_text,
            "confidence": primary_confidence,
            "top_3": top_3,
            "description": description
        }
        
        # Local analysis uses 0 tokens
        return details, (0, 0)

classic_service = ClassicService()
