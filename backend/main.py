"""
FastAPI application for PESTCURE - AI Pest Detection System
"""
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from app.config import settings
from app.database import engine, Base
from app.routers import auth, images, predictions, thresholds

# Load environment variables
load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="PESTCURE API",
    description="AI-powered pest detection and management system",
    version="1.0.0"
)

# Add CORS middleware
origins = settings.CORS_ORIGINS if isinstance(settings.CORS_ORIGINS, list) else settings.CORS_ORIGINS.split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(images.router, prefix="/api/images", tags=["Images"])
app.include_router(predictions.router, prefix="/api/predictions", tags=["Predictions"])
app.include_router(thresholds.router, prefix="/api/thresholds", tags=["Thresholds"])


@app.get("/")
def read_root():
    return {
        "app": "PESTCURE API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG
    )
