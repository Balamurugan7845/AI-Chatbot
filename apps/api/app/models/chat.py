from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, constr


class ChatMessage(BaseModel):
    role: Literal["user", "bot"]
    text: constr(min_length=1)


class ChatModel(BaseModel):
    user: str  # stores user email
    message: constr(min_length=1)
    response: constr(min_length=1)
    created_at: datetime = Field(default_factory=datetime.utcnow)
