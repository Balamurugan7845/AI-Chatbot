"""AI chat formatting and Gemini streaming service."""

from typing import Optional
from google import genai

from app.core.config import settings

_genai_client: Optional[genai.Client] = None


def get_genai_client() -> genai.Client:
    """Return a lazily initialized Google GenAI client."""
    global _genai_client
    if _genai_client is None:
        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY missing in environment")
        _genai_client = genai.Client(api_key=settings.GEMINI_API_KEY)
    return _genai_client


def detect_format(message: str) -> str:
    """Infer response formatting preference from the user prompt."""
    msg = (message or "").lower()

    if "bullet" in msg or "points" in msg:
        return "bullet"
    if "paragraph" in msg:
        return "paragraph"
    if "structured" in msg or "format" in msg:
        return "structured"

    return "default"


def build_prompt(message: str) -> str:
    """Wrap user message with formatting instructions when requested."""
    format_type = detect_format(message)

    if format_type == "structured":
        return f"Structured format:\n{message}"
    if format_type == "bullet":
        return f"Bullet points:\n{message}"
    if format_type == "paragraph":
        return f"Paragraph:\n{message}"

    return message


def generate_chat_stream(message: str):
    """Invoke Gemini streaming generation for the formatted prompt."""
    client = get_genai_client()
    prompt = build_prompt(message)
    return client.models.generate_content_stream(
        model="gemini-2.5-flash",
        contents=prompt,
    )
