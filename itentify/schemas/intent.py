from pydantic import BaseModel, Field
from typing import List, Optional

class IntentRequest(BaseModel):
    """Request model for intent classification"""
    text: str = Field(..., description="The text to classify for intent")
    intents: Optional[List[str]] = Field(None, description="Custom list of intents to classify against")

class IntentResponse(BaseModel):
    """Response model for intent classification"""
    intent: str = Field(..., description="The classified intent")
    confidence: Optional[float] = Field(None, description="Confidence score of the classification")

class ErrorResponse(BaseModel):
    """Error response model"""
    error: str = Field(..., description="Error message")
    details: Optional[str] = Field(None, description="Additional error details")

class IntentsResponse(BaseModel):
    """Response model for supported intents"""
    intents: List[str] = Field(..., description="List of supported intents")
