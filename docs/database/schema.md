# Database Schema (MongoDB)

Database name defaults to `chatbot` (`DB_NAME`).

## Collections & Indexes

1. `users`
   - Fields: `email` (string), `password` (bcrypt hash), `created_at` (UTC datetime)
   - Indexes: `email` (unique)
2. `chats`
   - Fields: `user` (email), `message` (string), `response` (string), `created_at` (UTC datetime)
   - Indexes: `user`, `created_at` (descending)
3. `blacklist`
   - Fields: `token` (JWT string), `created_at` (UTC datetime)
   - Indexes: `token` (unique), `created_at` (TTL 86400 seconds)
4. `sessions`
   - Fields: `email` (string), `token` (JWT string), `created_at` (UTC datetime)
   - Indexes: `email` (unique)
