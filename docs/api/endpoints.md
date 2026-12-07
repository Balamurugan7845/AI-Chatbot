# API Endpoints

All endpoints are served from `apps/api` (`app/main.py`) with no breaking URL or payload changes:

| Method | Path | Auth | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | No | Root status check (`{"message": "Backend running 🚀"}`) |
| `GET` | `/health` | No | Health check (`{"status": "ok"}`) |
| `POST` | `/register` | No | Register a new user (`email`, `password` >= 6 chars) |
| `POST` | `/login` | No | Authenticate user, rotate active session, return JWT `token` |
| `POST` | `/logout` | Bearer | Blacklist current token and clear active session |
| `POST` | `/chat-stream` | Bearer | Stream Gemini AI response (`text/plain`) and persist to MongoDB |
