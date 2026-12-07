"""Authentication API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials

from app.middleware.auth import security
from app.schemas.auth import TokenResponse, UserModel
from app.services import auth_service

router = APIRouter()


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserModel):
    """Register a new user account."""
    return auth_service.register_user(user)


@router.post("/login", response_model=TokenResponse)
def login(user: UserModel):
    """Authenticate user credentials and return a JWT token."""
    return auth_service.login_user(user)


@router.post("/logout")
def logout(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """Invalidate the current JWT token."""
    if not credentials:
        raise HTTPException(401, "Missing token")

    return auth_service.logout_user(credentials.credentials)
