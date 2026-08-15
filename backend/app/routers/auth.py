"""
Authentication routes (placeholder for MVP)
"""
from fastapi import APIRouter

router = APIRouter()


@router.post("/login")
def login(username: str, password: str):
    """User login endpoint"""
    return {
        "access_token": "dummy_token",
        "token_type": "bearer",
        "message": "Authentication placeholder for MVP"
    }


@router.post("/register")
def register(username: str, email: str, password: str):
    """User registration endpoint"""
    return {
        "id": 1,
        "username": username,
        "email": email,
        "message": "User created (placeholder)"
    }
