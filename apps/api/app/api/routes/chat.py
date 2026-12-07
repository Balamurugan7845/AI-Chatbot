"""Chat API routes."""

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, StreamingResponse

from app.middleware.auth import get_current_user
from app.repositories import chat_repository
from app.schemas.chat import ChatRequest
from app.services.chat_service import generate_chat_stream
from app.services.rate_limiter import check_rate_limit

router = APIRouter()


@router.post("/chat-stream")
async def chat_stream(
    req: ChatRequest,
    request: Request,
    user: str = Depends(get_current_user),
):
    """Stream AI chat response and persist the conversation turn to MongoDB."""
    check_rate_limit(user, request)

    try:
        stream = generate_chat_stream(req.message)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

    async def generate():
        full = ""
        for chunk in stream:
            if await request.is_disconnected():
                break
            if hasattr(chunk, "text") and chunk.text:
                full += chunk.text
                yield chunk.text

        chat_repository.save_chat_message(
            user=user,
            message=req.message,
            response=full,
        )

    return StreamingResponse(generate(), media_type="text/plain")
