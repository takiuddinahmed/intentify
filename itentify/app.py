from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="Intentify API",
    description="A FastAPI service for classifying user intents using LLM models",
    version="1.0.0"
)

# Include the API routes
app.include_router(router)
