# Architecture Overview

The AI Chatbot monorepo separates the Python FastAPI backend and the React + Vite frontend while sharing frontend configuration, utilities, and TypeScript contract types via pnpm workspaces and Turborepo.

## Workspace Layout

- `apps/api`: FastAPI service (`app/api/routes`, `app/core`, `app/middleware`, `app/models`, `app/repositories`, `app/schemas`, `app/services`).
- `apps/web`: React 19 + Vite 8 + Tailwind CSS v4 frontend (`src/components`, `src/pages`, `src/services`, `src/styles`).
- `packages/config`: Shared ESLint configuration (`@ai-chatbot/config`).
- `packages/types`: Shared TypeScript interfaces aligned with FastAPI Pydantic schemas (`@ai-chatbot/types`).
- `packages/utils`: Shared frontend utility functions (`@ai-chatbot/utils`).
