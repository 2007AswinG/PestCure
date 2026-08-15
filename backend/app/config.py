"""
Application configuration for PESTCURE
"""

from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


# ============================================================
# DIRECTORIES
# ============================================================

# D:\PESTCURE\backend
BACKEND_DIR = Path(__file__).resolve().parent.parent

# D:\PESTCURE\backend\uploads
UPLOAD_DIR = BACKEND_DIR / "uploads"

# Old local model path kept for compatibility
DEFAULT_MODEL_PATH = BACKEND_DIR / "yolov8n.pt"

# Make sure uploads directory exists
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# SETTINGS
# ============================================================

class Settings(BaseSettings):

    # --------------------------------------------------------
    # Application
    # --------------------------------------------------------

    APP_NAME: str = "PESTCURE API"

    VERSION: str = "1.0.0"

    DEBUG: bool = True

    # --------------------------------------------------------
    # Server
    # --------------------------------------------------------

    API_HOST: str = "0.0.0.0"

    API_PORT: int = 8000

    # --------------------------------------------------------
    # Database
    # --------------------------------------------------------

    DATABASE_URL: str = "sqlite:///./pestcure.db"

    # --------------------------------------------------------
    # Uploads
    # --------------------------------------------------------

    UPLOAD_DIR: str = str(UPLOAD_DIR)

    MAX_UPLOAD_SIZE: int = 10 * 1024 * 1024

    # --------------------------------------------------------
    # Old local YOLO settings
    # --------------------------------------------------------

    MODEL_PATH: str = str(DEFAULT_MODEL_PATH)

    MODEL_CONFIDENCE_THRESHOLD: float = 0.25

    # --------------------------------------------------------
    # Roboflow
    # --------------------------------------------------------

    ROBOFLOW_API_KEY: str = ""

    ROBOFLOW_API_URL: str = "https://serverless.roboflow.com"

    ROBOFLOW_WORKSPACE: str = "ganesamoorthikvp7-gmail-com"

    ROBOFLOW_WORKFLOW_ID: str = (
        "pestcure-vpestcure-2-yolov8n-t1-logic"
    )

    # --------------------------------------------------------
    # CORS
    # --------------------------------------------------------

    CORS_ORIGINS: str = (
        "http://localhost:3000,"
        "http://127.0.0.1:3000,"
        "http://localhost:3001"
    )

    # --------------------------------------------------------
    # Pydantic settings
    # --------------------------------------------------------

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


# ============================================================
# SETTINGS INSTANCE
# ============================================================

settings = Settings() 