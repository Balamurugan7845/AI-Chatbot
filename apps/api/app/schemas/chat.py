"""Chat Pydantic request and response schemas."""

from pydantic import BaseModel, constr


class ChatRequest(BaseModel):
    """Request schema for streaming and standard chat endpoints."""

    message: constr(min_length=1, max_length=2000)


class MessageResponse(BaseModel):
    """Response schema for non-streaming chat replies."""

    response: str


class ErrorResponse(BaseModel):
    """Standard error response schema."""

    error: str
