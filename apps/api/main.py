"""Compatibility entry point so `uvicorn main:app` works from apps/api."""

from app.main import app

__all__ = ["app"]
