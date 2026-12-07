"""Database document models preserving existing MongoDB schemas."""

from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, EmailStr, Field, constr


class UserInDB(BaseModel):
    """User document stored in the MongoDB `users` collection."""

    id: Optional[str] = Field(default=None, alias="_id")
    email: EmailStr
    password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True


class ChatMessage(BaseModel):
    """Single chat message entry."""

    role: Literal["user", "bot"]
    text: constr(min_length=1)


class ChatModel(BaseModel):
    """Chat exchange document stored in the MongoDB `chats` collection."""

    user: str
    message: constr(min_length=1)
    response: constr(min_length=1)
    created_at: datetime = Field(default_factory=datetime.utcnow)
