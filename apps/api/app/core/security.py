"""Password hashing and JWT token utilities."""

from datetime import datetime, timedelta
from typing import Dict, Optional

import bcrypt
import jwt

from app.core.config import settings
from app.core import database

ALGORITHM = "HS256"
ACCESS_EXPIRE_MINUTES = 60
REFRESH_EXPIRE_DAYS = 7


def _get_secrets() -> tuple[str, str]:
    secret = settings.JWT_SECRET or ("test-secret" if settings.TESTING else "")
    refresh_secret = settings.JWT_REFRESH_SECRET or (
        "test-refresh-secret" if settings.TESTING else ""
    )
    if not secret:
        raise ValueError("JWT_SECRET missing in environment")
    if not refresh_secret:
        raise ValueError("JWT_REFRESH_SECRET missing in environment")
    return secret, refresh_secret


def hash_password(password: str) -> str:
    """Hash a plaintext password using bcrypt."""
    if not password or not isinstance(password, str):
        raise ValueError("Invalid password")
    password_bytes = password.encode("utf-8")[:72]
    return bcrypt.hashpw(password_bytes, bcrypt.gensalt()).decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    """Verify a plaintext password against a stored bcrypt hash."""
    try:
        password_bytes = password.encode("utf-8")[:72]
        return bcrypt.checkpw(password_bytes, hashed.encode("utf-8"))
    except Exception:
        return False


def create_access_token(user: Dict) -> str:
    """Create a signed JWT access token for an authenticated user."""
    if not user or "_id" not in user:
        raise ValueError("Invalid user object")

    secret, _ = _get_secrets()
    payload = {
        "id": str(user["_id"]),
        "email": user.get("email"),
        "role": user.get("role", "user"),
        "token_version": user.get("token_version", 0),
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(minutes=ACCESS_EXPIRE_MINUTES),
    }
    return jwt.encode(payload, secret, algorithm=ALGORITHM)


def create_refresh_token(user: Dict) -> str:
    """Create a signed JWT refresh token for an authenticated user."""
    if not user or "_id" not in user:
        raise ValueError("Invalid user object")

    _, refresh_secret = _get_secrets()
    payload = {
        "id": str(user["_id"]),
        "token_version": user.get("token_version", 0),
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(days=REFRESH_EXPIRE_DAYS),
    }
    return jwt.encode(payload, refresh_secret, algorithm=ALGORITHM)


def decode_access_token(token: str) -> Optional[Dict]:
    """Decode and validate an access token, checking the token blacklist."""
    try:
        if database.blacklist is not None and database.blacklist.find_one({"token": token}):
            return None

        secret, _ = _get_secrets()
        payload = jwt.decode(token, secret, algorithms=[ALGORITHM])

        if not payload or "id" not in payload:
            return None

        return payload
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None


def decode_refresh_token(token: str) -> Optional[Dict]:
    """Decode and validate a refresh token."""
    try:
        _, refresh_secret = _get_secrets()
        payload = jwt.decode(token, refresh_secret, algorithms=[ALGORITHM])

        if not payload or "id" not in payload:
            return None

        return payload
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        return None


def blacklist_token(token: str) -> None:
    """Add a token to the MongoDB blacklist collection."""
    if database.blacklist is None:
        return
    try:
        database.blacklist.insert_one(
            {
                "token": token,
                "created_at": datetime.utcnow(),
            }
        )
    except Exception as e:
        print("Blacklist error:", str(e))


def init_blacklist_index() -> None:
    """Ensure unique index on blacklist.token."""
    if database.blacklist is None:
        return
    try:
        database.blacklist.create_index("token", unique=True)
    except Exception as e:
        print("Index already exists or error:", str(e))
