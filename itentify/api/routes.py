from fastapi import APIRouter, HTTPException
from ..schemas.intent import IntentRequest, IntentResponse, ErrorResponse, IntentsResponse
from ..services.intent_service import IntentService
import requests

router = APIRouter()

@router.get("/", response_model=dict)
async def root():
    """Health check endpoint"""
    return {"message": "Intentify API is running", "version": "1.0.0"}

@router.get("/health", response_model=dict)
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "intentify"}

@router.get("/intents", response_model=IntentsResponse)
async def get_supported_intents():
    """Get list of supported intents"""
    intents = IntentService.get_supported_intents()
    return IntentsResponse(intents=intents)

@router.post("/intent", response_model=IntentResponse, responses={400: {"model": ErrorResponse}, 500: {"model": ErrorResponse}})
async def parse_intent(request: IntentRequest):
    """
    Classify the intent of a user query
    
    Args:
        request: IntentRequest containing the text to classify and optional custom intents
        
    Returns:
        IntentResponse with the classified intent
        
    Raises:
        HTTPException: If the model API is unavailable or returns an error
    """
    try:
        intent = IntentService.classify_intent(
            text=request.text,
            custom_intents=request.intents
        )
        return IntentResponse(intent=intent)
    except requests.exceptions.Timeout:
        raise HTTPException(status_code=500, detail="Model API request timed out")
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Model API request failed: {str(e)}")
    except ValueError as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Failed to extract intent from response: {str(e)}"
        )
