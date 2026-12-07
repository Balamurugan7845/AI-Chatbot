"""Application configuration loaded from environment variables."""

import os
from pathlib import Path
from dotenv import load_dotenv

# Resolve apps/api/.env first, then fallback to monorepo root .env
API_DIR = Path(__file__).resolve().parents[2]
ROOT_DIR = API_DIR.parent.parent

for env_candidate in (API_DIR / ".env", ROOT_DIR / ".env"):
    if env_candidate.exists():
        load_dotenv(env_candidate)
        break
else:
    load_dotenv()


class Settings:
    """Centralized runtime settings preserving existing env var names."""

    def __init__(self) -> None:
        self.GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
        self.MONGO_URI: str = os.getenv("MONGO_URI", "")
        self.DB_NAME: str = os.getenv("DB_NAME", "chatbot")
        self.JWT_SECRET: str = os.getenv("JWT_SECRET", "")
        self.JWT_REFRESH_SECRET: str = os.getenv("JWT_REFRESH_SECRET", "")
        self.MAX_REQUESTS: int = int(os.getenv("MAX_REQUESTS", 5))
        self.CORS_ORIGINS: list[str] = self._parse_cors_origins(
            os.getenv("CORS_ORIGINS", "*")
        )
        self.TESTING: bool = os.getenv("TESTING", "0") == "1"

    @staticmethod
    def _parse_cors_origins(raw: str) -> list[str]:
        origins = [origin.strip() for origin in raw.split(",") if origin.strip()]
        return origins or ["*"]

    def validate_required(self) -> None:
        """Validate required secrets in non-testing environments."""
        if self.TESTING:
            return
        if not self.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY missing in environment")
        if not self.JWT_SECRET:
            raise ValueError("JWT_SECRET missing in environment")
        if not self.JWT_REFRESH_SECRET:
            raise ValueError("JWT_REFRESH_SECRET missing in environment")


settings = Settings()
