"""Repository for MongoDB `users` collection operations."""

from datetime import datetime
from typing import Any, Dict, Optional

from app.core import database


def find_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    """Find a user document by normalized email."""
    return database.users.find_one({"email": email})


def create_user(email: str, hashed_password: str) -> Any:
    """Insert a new user document into MongoDB."""
    return database.users.insert_one(
        {
            "email": email,
            "password": hashed_password,
            "created_at": datetime.utcnow(),
        }
    )
