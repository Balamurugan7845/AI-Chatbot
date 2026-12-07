"""Repository for MongoDB `chats` collection operations."""

from datetime import datetime
from typing import Any

from app.core import database


def save_chat_message(user: str, message: str, response: str) -> Any:
    """Persist a user prompt and AI response to MongoDB."""
    return database.chats.insert_one(
        {
            "user": user,
            "message": message,
            "response": response,
            "created_at": datetime.utcnow(),
        }
    )
