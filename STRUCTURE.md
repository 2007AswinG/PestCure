"""
Directory structure and setup instructions

This file documents the expected folder structure and setup steps.
"""

# PESTCURE Folder Structure

## data/
Raw pest images organized by species:
- raw/Aphids/ - 50 aphid images (JPG/PNG)
- raw/Mites/ - 50 mite images
- raw/Whitefly/ - 50 whitefly images
- raw/Ladybird/ - 50 ladybird images
- dataset/ - Created after running prepare_dataset.py
  - images/
    - train/
    - val/
    - test/
  - labels/ (for future YOLO detection models)
  - dataset.yaml

## model/
ML model files:
- yolov8_pest_classifier.pt - Trained model (created after training)
- runs/ - Training artifacts (created during training)

## backend/
FastAPI Python application:
- main.py - Entry point
- requirements.txt - Python dependencies
- .env.example - Environment template
- Dockerfile - Docker image definition
- app/
  - __init__.py
  - config.py - Settings
  - database.py - SQLAlchemy setup
  - models/ - ORM models
    - pest.py
    - report.py
  - schemas/ - Pydantic models
    - pest.py
    - report.py
  - routers/ - API endpoints
    - auth.py
    - images.py
    - predictions.py
    - thresholds.py
  - ml/ - Machine learning
    - inference.py - YOLOv8 predictions
    - training.py - Training pipeline
  - db/ - Database
    - init_db.py - Initialization & seed data

## frontend/
React web application:
- package.json - Dependencies
- .env.example - Environment template
- Dockerfile - Docker image
- public/
  - index.html
- src/
  - App.jsx
  - index.jsx
  - App.css
  - index.css
  - api/
    - client.js - API wrapper
  - components/
    - ImageUpload.jsx
    - PestForm.jsx
    - Report.jsx
  - pages/
    - DetectionPage.jsx

## scripts/
Utility scripts:
- prepare_dataset.py - Organize images for training
- train_model.py - Train YOLOv8 model
- init_database.py - Initialize PostgreSQL

## Docker/Compose Files
- docker-compose.yml - Full stack orchestration
- backend/Dockerfile - Backend image
- frontend/Dockerfile - Frontend image

## Root
- .gitignore - Git ignore rules
- README.md - Main documentation
- STRUCTURE.md - This file
