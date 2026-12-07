"""Authentication business logic."""

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError

from app.core.security import create_access_token, hash_password, verify_password
from app.repositories import session_repository, user_repository
from app.schemas.auth import UserModel


def register_user(user: UserModel) -> dict:
    """Register a new user with hashed password."""
    try:
        email = user.email.strip().lower()
        if not email:
            raise HTTPException(400, "Email cannot be empty")
        if len(user.password) < 6:
            raise HTTPException(400, "Password must be at least 6 characters")

        user_repository.create_user(email=email, hashed_password=hash_password(user.password))
        return {"message": "User created successfully"}
    except HTTPException:
        raise
    except DuplicateKeyError:
        raise HTTPException(400, "User already exists")
    except Exception as e:
        print("REGISTER ERROR:", e)
        raise HTTPException(500, str(e))


def login_user(user: UserModel) -> dict:
    """Authenticate user, invalidate any prior session, and issue a new JWT."""
    try:
        email = user.email.strip().lower()
        db_user = user_repository.find_user_by_email(email)

        if not db_user or not verify_password(user.password, db_user["password"]):
            raise HTTPException(401, "Invalid credentials")

        existing = session_repository.find_session_by_email(email)
        if existing:
            session_repository.add_token_to_blacklist(existing["token"])
            session_repository.delete_session_by_email(email)

        token = create_access_token(db_user)
        session_repository.create_session(email=email, token=token)
        return {"token": token}
    except HTTPException:
        raise
    except Exception as e:
        print("LOGIN ERROR:", e)
        raise HTTPException(500, str(e))


def logout_user(token: str) -> dict:
    """Blacklist the current JWT and remove its active session."""
    session_repository.add_token_to_blacklist(token)
    session_repository.delete_session_by_token(token)
    return {"message": "Logged out successfully"}
