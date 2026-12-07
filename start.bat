@echo off
echo ===============================
echo Starting AI Chatbot Monorepo
echo ===============================

IF NOT EXIST node_modules (
    echo Installing workspace dependencies...
    call pnpm install
)

echo Starting Backend (apps/api)...
start cmd /k "pnpm dev:api"

echo Starting Frontend (apps/web)...
start cmd /k "pnpm dev:web"

echo ===============================
echo Project Started Successfully
echo ===============================
pause
