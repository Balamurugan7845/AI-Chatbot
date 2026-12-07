# AI Chatbot API (`apps/api`)

FastAPI backend service for authentication, rate limiting, MongoDB persistence, and streaming Google Gemini responses.

## Run Locally

From the repository root:

```bash
pnpm dev:api
```

Or directly from `apps/api`:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Run Tests

```bash
pnpm --filter @ai-chatbot/api test
```
