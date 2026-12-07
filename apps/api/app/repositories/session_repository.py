"""Repository for MongoDB `sessions` and `blacklist` collection operations."""

from datetime import datetime
from typing import Any, Dict, Optional

from app.core import database


def find_session_by_email(email: str) -> Optional[Dict[str, Any]]:
    """Retrieve the active session for a user email."""
    return database.sessions.find_one({"email": email})


def create_session(email: str, token: str) -> Any:
    """Persist a new active session document."""
    return database.sessions.insert_one(
        {"email": email, "token": token, "created_at": datetime.utcnow()}
    )


def delete_session_by_email(email: str) -> Any:
    """Remove active session(s) for an email."""
    return database.sessions.delete_one({"email": email})


def delete_session_by_token(token: str) -> Any:
    """Remove an active session matching a specific token."""
    return database.sessions.delete_one({"token": token})


def is_token_blacklisted(token: str) -> bool:
    """Return True if the token has been blacklisted."""
    return database.blacklist.find_one({"token": token}) is not None


def add_token_to_blacklist(token: str) -> Any:
    """Insert a token into the blacklist collection."""
    return database.blacklist.insert_one(
        {"token": token, "created_at": datetime.utcnow()}
    )
