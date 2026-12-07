"""In-memory per-user request rate limiter."""

import os
from fastapi import HTTPException, Request

from app.core.config import settings

user_limits: dict[str, int] = {}


def check_rate_limit(user: str, request: Request) -> None:
    """Enforce per-user request limit configured via MAX_REQUESTS."""
    max_requests = int(os.getenv("MAX_REQUESTS", settings.MAX_REQUESTS))
    identifier = user or f"anon:{request.client.host if request.client else 'unknown'}"

    if identifier not in user_limits:
        user_limits[identifier] = 0

    if user_limits[identifier] >= max_requests:
        raise HTTPException(429, "Daily limit reached")

    user_limits[identifier] += 1
