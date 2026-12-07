"""Authentication middleware / FastAPI dependency."""

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.security import decode_access_token
from app.repositories import session_repository

security = HTTPBearer(auto_error=False)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> str:
    """Validate Bearer JWT token against blacklist and active session store."""
    if not credentials:
        raise HTTPException(401, "Missing Authorization header")

    token = credentials.credentials

    if session_repository.is_token_blacklisted(token):
        raise HTTPException(401, "Token expired. Login again")

    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(401, "Invalid or expired token")

    email = payload.get("email")
    session = session_repository.find_session_by_email(email)

    if not session or session["token"] != token:
        raise HTTPException(401, "Session expired. Login again")

    return email
