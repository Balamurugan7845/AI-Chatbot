"""Authentication Pydantic request and response schemas."""

from pydantic import BaseModel, EmailStr, constr


class UserModel(BaseModel):
    """Request schema for user registration and login."""

    email: EmailStr
    password: constr(min_length=6, max_length=128)


class TokenResponse(BaseModel):
    """Response schema containing a JWT access token."""

    token: str
