# Deployment Guide (Docker & Render)

## Render (`render.yaml`)

- Service: `ai-chatbot-backend` (`env: python`)
- `rootDir`: `apps/api`
- `buildCommand`: `pip install -r requirements.txt`
- `startCommand`: `uvicorn app.main:app --host 0.0.0.0 --port 10000`
- `healthCheckPath`: `/health`

Configure `MONGO_URI`, `DB_NAME`, `JWT_SECRET`, `JWT_REFRESH_SECRET`, `GEMINI_API_KEY`, `MAX_REQUESTS`, and `CORS_ORIGINS` in the Render dashboard.

## Docker Compose (`docker-compose.yml`)

```bash
docker compose up --build
```

- API: `http://localhost:8000` (container port `10000`)
- Web: `http://localhost:5173` (Nginx serving `apps/web/dist`)
