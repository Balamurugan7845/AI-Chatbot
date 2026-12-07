from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field, constr


class UserModel(BaseModel):
    email: EmailStr
    password: constr(min_length=6, max_length=128)


class UserInDB(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    email: EmailStr
    password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
