"""Health check endpoints."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/")
def home():
    """Root health endpoint preserved from original backend."""
    return {"message": "Backend running 🚀"}


@router.get("/health")
def health():
    """Structured health check endpoint for Docker and Render."""
    return {"status": "ok"}
