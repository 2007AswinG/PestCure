"""
Image upload and management routes
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session
import os
import uuid
from datetime import datetime
from app.database import get_db
from app.config import settings
from app.ml.inference import predict_pest

router = APIRouter()


@router.post("/upload")
async def upload_image(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Upload an image for pest detection
    Returns: image_id and temporary predictions
    """
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Generate unique filename
        file_ext = os.path.splitext(file.filename)[1]
        unique_filename = f"{uuid.uuid4()}{file_ext}"
        file_path = os.path.join(settings.UPLOAD_DIR, unique_filename)
        
        # Save file
        contents = await file.read()
        if len(contents) > settings.MAX_UPLOAD_SIZE:
            raise HTTPException(status_code=413, detail="File too large")
        
        with open(file_path, "wb") as f:
            f.write(contents)
        
        # Run ML inference
        detection_result = await predict_pest(file_path)
        
        return {
            "image_id": unique_filename,
            "image_path": file_path,
            "detection": detection_result,
            "timestamp": datetime.now().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/preview/{image_id}")
def get_image_preview(image_id: str):
    """Get uploaded image for preview"""
    file_path = os.path.join(settings.UPLOAD_DIR, image_id)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Image not found")
    
    return {
        "image_id": image_id,
        "path": file_path,
        "url": f"/api/images/file/{image_id}"
    }
