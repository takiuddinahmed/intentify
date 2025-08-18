import os
from typing import List

class Settings:
    """Application settings"""
    
    # API Configuration
    MODEL_API: str = os.getenv("MODEL_API", "http://model:8080/completion")
    
    # Default intents
    DEFAULT_INTENTS: List[str] = [
        "buy_product",
        "search_product", 
        "compare_products",
        "ask_review",
        "check_availability"
    ]
    
    # Model configuration
    MODEL_TEMPERATURE: float = 0.0
    MODEL_TOP_P: float = 1.0
    MODEL_TOP_K: int = 0
    MODEL_N_PREDICT: int = 16
    MODEL_STREAM: bool = False
    
    # Request timeout
    REQUEST_TIMEOUT: int = 30

# Global settings instance
settings = Settings()
