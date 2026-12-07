# 🤖 AI Chatbot Monorepo

A full-stack AI Chatbot application restructured into a scalable **PNPM + Turborepo** monorepo, preserving the **FastAPI** backend, **React + Vite** frontend, **MongoDB** persistence, **JWT** authentication, and **Google Gemini** streaming integration.

---

## 1. Project Overview

- **Authentication & Sessions**: User registration, login, bcrypt password hashing, JWT access tokens, single-active-session enforcement, and token blacklisting on logout.
- **Real-time AI Chat**: Streaming responses powered by Google Gemini (`gemini-2.5-flash`) with response format detection (`structured`, `bullet`, `paragraph`, `default`) and per-user rate limiting.
- **Chat Interface**: Responsive desktop/mobile layout with sidebar session history (`localStorage`), typing indicator, stop-generation control, and copy-to-clipboard.

---

## 2. Architecture

- `apps/api`: Python FastAPI backend organized by routes, middleware, services, repositories, models, schemas, and core config/database/security.
- `apps/web`: React 19 + Vite 8 + Tailwind CSS v4 frontend organized by pages, feature/layout/common components, services, and styles.
- `packages/config`: Shared ESLint base configuration (`@ai-chatbot/config`).
- `packages/types`: Shared TypeScript interfaces aligned with FastAPI Pydantic schemas (`@ai-chatbot/types`).
- `packages/utils`: Shared frontend utilities (`@ai-chatbot/utils`).

---

## 3. Folder Structure

```text
ai-chatbot/
├── apps/
│   ├── api/
│   │   ├── app/
│   │   │   ├── api/routes/       # auth.py, chat.py, health.py
│   │   │   ├── core/             # config.py, database.py, security.py
│   │   │   ├── middleware/       # auth.py (Bearer JWT dependency)
│   │   │   ├── models/           # domain.py
│   │   │   ├── repositories/     # user, session, chat repositories
│   │   │   ├── schemas/          # auth.py, chat.py
│   │   │   ├── services/         # auth_service.py, chat_service.py, rate_limiter.py
│   │   │   └── main.py           # FastAPI entry point
│   │   ├── tests/                # unittest suite (test_api.py)
│   │   ├── Dockerfile
│   │   ├── main.py               # Compatibility entry point
│   │   ├── package.json
│   │   ├── README.md
│   │   └── requirements.txt
│   └── web/
│       ├── public/
│       ├── src/
│       │   ├── assets/
│       │   ├── components/
│       │   │   ├── chat/         # ChatWindow, MessageBubble, TypingIndicator
│       │   │   ├── common/       # ProtectedRoute
│       │   │   └── layout/       # Sidebar
│       │   ├── pages/            # AuthPage, Chat, ChatLayout, Login, Register
│       │   ├── services/         # config.js, chatApi.js
│       │   ├── styles/           # index.css
│       │   ├── App.jsx
│       │   ├── api.js
│       │   └── main.jsx
│       ├── Dockerfile
│       ├── eslint.config.js
│       ├── index.html
│       ├── package.json
│       └── vite.config.js
├── packages/
│   ├── config/                   # Shared ESLint configuration
│   ├── types/                    # Shared TypeScript API contracts
│   └── utils/                    # Shared frontend utility helpers
├── infrastructure/
│   └── docker/nginx.conf
├── docs/
│   ├── architecture/overview.md
│   ├── api/endpoints.md
│   ├── database/schema.md
│   └── deployment/render-and-docker.md
├── scripts/
│   └── run-python.mjs            # Cross-platform .venv Python runner
├── .github/workflows/ci.yml
├── .env.example
├── .gitignore
├── docker-compose.yml
├── LICENSE
├── package.json
├── pnpm-lock.yaml
├── pnpm-workspace.yaml
├── render.yaml
├── start.bat
└── turbo.json
```

---

## 4. Technology Stack

- **Backend**: Python 3.13, FastAPI, Uvicorn, PyMongo, PyJWT, bcrypt, Google GenAI SDK (`google-genai`), Pydantic
- **Frontend**: React 19, Vite 8, Tailwind CSS v4, React Router v7, Framer Motion, Axios, Lucide React
- **Database**: MongoDB (Atlas / standard MongoDB)
- **Monorepo**: pnpm workspaces (`10.15.0`) + Turborepo (`2.x`)
- **Containers & CI**: Docker, Docker Compose, Nginx, GitHub Actions, Render

---

## 5. Prerequisites

- **Node.js** `>= 20` (tested with `v24.20.0`)
- **pnpm** `10.15.0` (`corepack enable`)
- **Python** `3.13`
- **MongoDB** URI (MongoDB Atlas or local)
- **Google Gemini API Key**
- **Docker** (optional, for containerized builds)

---

## 6. Installation

```bash
git clone https://github.com/Balamurugan7845/AI-Chatbot.git
cd ai-chatbot
pnpm install
```

---

## 7. Backend Setup (`apps/api`)

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r apps/api/requirements.txt
```

---

## 8. Frontend Setup (`apps/web`)

Frontend workspace dependencies are installed at the root via `pnpm install`.

---

## 9. Environment Configuration

Copy `.env.example` into app-specific environment files (never commit `.env` files):

- **Backend (`apps/api/.env`)**:
  - `MONGO_URI`: MongoDB connection string
  - `DB_NAME`: Database name (default: `chatbot`)
  - `JWT_SECRET`: Secret key for access tokens
  - `JWT_REFRESH_SECRET`: Secret key for refresh tokens
  - `GEMINI_API_KEY`: Google Gemini API key
  - `MAX_REQUESTS`: Per-user request limit (default: `5`)
  - `CORS_ORIGINS`: Comma-separated allowed origins (default: `*` for dev)

- **Frontend (`apps/web/.env`)**:
  - `VITE_API_URL`: Public backend URL (e.g., `http://localhost:8000`)

---

## 10. Database Setup

On startup, `apps/api/app/core/database.py` connects to MongoDB and ensures indexes on:

- `users`: unique index on `email`
- `chats`: indexes on `user` and `created_at` (descending)
- `blacklist`: unique index on `token` and TTL index on `created_at` (`expireAfterSeconds=86400`)
- `sessions`: unique index on `email`

---

## 11. Development Commands

Run from the repository root:

```bash
pnpm dev          # Start both API and Web via Turborepo
pnpm dev:api      # Start FastAPI on http://localhost:8000
pnpm dev:web      # Start Vite dev server on http://localhost:5173
pnpm build        # Build frontend and compile-check Python backend
pnpm lint         # Run ESLint, Node syntax check, and Python compileall
pnpm test         # Run backend unittest suite and package unit tests
pnpm typecheck    # Run workspace typechecks
pnpm clean        # Remove build and cache artifacts
```

On Windows, you can also run `start.bat`.

---

## 12. Testing

- **Run all workspace tests**: `pnpm test`
- **Backend only**: `pnpm --filter @ai-chatbot/api test` (uses `TESTING=1` with mocked repositories/GenAI client in `apps/api/tests/test_api.py`)
- **Frontend build & lint**: `pnpm --filter @ai-chatbot/web build` and `pnpm --filter @ai-chatbot/web lint`

---

## 13. Docker Setup

Build and start both services with Docker Compose:

```bash
docker compose up --build
```

- Backend API: `http://localhost:8000` (health check at `/health`)
- Frontend Web: `http://localhost:5173`

---

## 14. Render Deployment

`render.yaml` configures the backend service at `rootDir: apps/api`:

- **Build command**: `pip install -r requirements.txt`
- **Start command**: `uvicorn app.main:app --host 0.0.0.0 --port 10000`
- **Health check**: `/health`

Set `MONGO_URI`, `DB_NAME`, `JWT_SECRET`, `JWT_REFRESH_SECRET`, `GEMINI_API_KEY`, `MAX_REQUESTS`, and `CORS_ORIGINS` in the Render environment settings.

---

## 15. Troubleshooting

- **`401 Unauthorized`**: Ensure the Bearer token is present and has not been invalidated by a newer login or `/logout`.
- **CORS errors**: Set `CORS_ORIGINS` in `apps/api/.env` to match your frontend origin (e.g., `http://localhost:5173`).
- **`GEMINI_API_KEY` or `MONGO_URI` missing**: Verify `apps/api/.env` exists or the variables are exported in your environment.
- **Python not found by pnpm**: Ensure `.venv` exists at the repository root or `python` is on your `PATH`.
