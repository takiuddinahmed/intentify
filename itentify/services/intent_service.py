import requests
from typing import Dict, Any, List
from ..config.settings import settings

class IntentService:
    """Service for handling intent classification logic"""
    
    @staticmethod
    def create_prompt(text: str, intents: List[str] = None) -> str:
        """Create the prompt for intent classification"""
        if intents is None:
            intents = settings.DEFAULT_INTENTS
        
        intents_str = ", ".join(intents)
        return f"Act as intent classifier. Return only one of the following intents: {intents_str}. Do not output anything else. The user's query is: {text}"
    
    @staticmethod
    def extract_intent_from_response(response: Dict[str, Any]) -> str:
        """Extract intent from various possible response structures"""
        if "content" in response:
            if isinstance(response["content"], str):
                return response["content"].strip()
            elif isinstance(response["content"], list) and len(response["content"]) > 0:
                return response["content"][0]["text"].strip()
            else:
                raise ValueError("Unexpected content structure")
        elif "choices" in response and len(response["choices"]) > 0:
            return response["choices"][0]["text"].strip()
        elif "response" in response:
            return response["response"].strip()
        else:
            raise ValueError("Unexpected response structure")
    
    @staticmethod
    def classify_intent(text: str, custom_intents: List[str] = None) -> str:
        """
        Classify the intent of a given text
        
        Args:
            text: The text to classify
            custom_intents: Optional custom list of intents to classify against
            
        Returns:
            The classified intent
            
        Raises:
            requests.exceptions.RequestException: If the model API request fails
            ValueError: If the response structure is unexpected
        """
        prompt = IntentService.create_prompt(text, custom_intents)
        
        payload = {
            "prompt": prompt,
            "temperature": settings.MODEL_TEMPERATURE,
            "top_p": settings.MODEL_TOP_P,
            "top_k": settings.MODEL_TOP_K,
            "n_predict": settings.MODEL_N_PREDICT,
            "stream": settings.MODEL_STREAM
        }
        
        response = requests.post(
            settings.MODEL_API, 
            json=payload, 
            timeout=settings.REQUEST_TIMEOUT
        )
        response.raise_for_status()
        response_data = response.json()
        
        return IntentService.extract_intent_from_response(response_data)
    
    @staticmethod
    def get_supported_intents() -> List[str]:
        """Get the list of supported intents"""
        return settings.DEFAULT_INTENTS.copy()
