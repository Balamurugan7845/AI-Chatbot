"""Unit and integration tests for the FastAPI backend."""

import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

# Ensure apps/api is on sys.path and TESTING=1 is set before importing app
API_ROOT = Path(__file__).resolve().parents[1]
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

os.environ["TESTING"] = "1"
os.environ.setdefault("JWT_SECRET", "test-jwt-secret")
os.environ.setdefault("JWT_REFRESH_SECRET", "test-jwt-refresh-secret")
os.environ.setdefault("GEMINI_API_KEY", "test-gemini-key")

from fastapi.testclient import TestClient
from pymongo.errors import DuplicateKeyError

from app.main import app
from app.core.security import create_access_token, hash_password
from app.services import rate_limiter


class FakeStores:
    """In-memory stand-in for MongoDB collections during tests."""

    def __init__(self):
        self.users = {}
        self.sessions = {}
        self.blacklist = set()
        self.chats = []

    def find_user(self, email):
        return self.users.get(email)

    def create_user(self, email, hashed_password):
        if email in self.users:
            raise DuplicateKeyError("duplicate key")
        self.users[email] = {
            "_id": f"uid-{len(self.users) + 1}",
            "email": email,
            "password": hashed_password,
        }

    def find_session(self, email):
        return self.sessions.get(email)

    def create_session(self, email, token):
        self.sessions[email] = {"email": email, "token": token}

    def delete_session_by_email(self, email):
        self.sessions.pop(email, None)

    def delete_session_by_token(self, token):
        for email, sess in list(self.sessions.items()):
            if sess["token"] == token:
                self.sessions.pop(email, None)

    def is_blacklisted(self, token):
        return token in self.blacklist

    def add_blacklist(self, token):
        self.blacklist.add(token)

    def save_chat(self, user, message, response):
        self.chats.append({"user": user, "message": message, "response": response})


class TestBackendAPI(unittest.TestCase):
    def setUp(self):
        self.stores = FakeStores()
        rate_limiter.user_limits.clear()
        self.client = TestClient(app)

        self.patchers = [
            patch("app.repositories.user_repository.find_user_by_email", side_effect=self.stores.find_user),
            patch("app.repositories.user_repository.create_user", side_effect=self.stores.create_user),
            patch("app.repositories.session_repository.find_session_by_email", side_effect=self.stores.find_session),
            patch("app.repositories.session_repository.create_session", side_effect=self.stores.create_session),
            patch("app.repositories.session_repository.delete_session_by_email", side_effect=self.stores.delete_session_by_email),
            patch("app.repositories.session_repository.delete_session_by_token", side_effect=self.stores.delete_session_by_token),
            patch("app.repositories.session_repository.is_token_blacklisted", side_effect=self.stores.is_blacklisted),
            patch("app.repositories.session_repository.add_token_to_blacklist", side_effect=self.stores.add_blacklist),
            patch("app.repositories.chat_repository.save_chat_message", side_effect=self.stores.save_chat),
        ]
        for p in self.patchers:
            p.start()

    def tearDown(self):
        for p in self.patchers:
            p.stop()

    def test_health_endpoints(self):
        res_root = self.client.get("/")
        self.assertEqual(res_root.status_code, 200)
        self.assertIn("message", res_root.json())

        res_health = self.client.get("/health")
        self.assertEqual(res_health.status_code, 200)
        self.assertEqual(res_health.json(), {"status": "ok"})

    def test_register_and_duplicate_user(self):
        res = self.client.post("/register", json={"email": "user@example.com", "password": "secret123"})
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.json(), {"message": "User created successfully"})

        dup = self.client.post("/register", json={"email": "user@example.com", "password": "secret123"})
        self.assertEqual(dup.status_code, 400)

    def test_login_logout_and_token_validation(self):
        self.stores.create_user("user@example.com", hash_password("secret123"))

        bad = self.client.post("/login", json={"email": "user@example.com", "password": "wrongpass"})
        self.assertEqual(bad.status_code, 401)

        ok = self.client.post("/login", json={"email": "user@example.com", "password": "secret123"})
        self.assertEqual(ok.status_code, 200)
        token = ok.json()["token"]
        self.assertTrue(token)

        logout_res = self.client.post("/logout", headers={"Authorization": f"Bearer {token}"})
        self.assertEqual(logout_res.status_code, 200)
        self.assertTrue(self.stores.is_blacklisted(token))

    def test_chat_stream_requires_auth(self):
        res = self.client.post("/chat-stream", json={"message": "Hello"})
        self.assertEqual(res.status_code, 401)

    def test_chat_stream_and_rate_limit(self):
        self.stores.create_user("chat@example.com", hash_password("secret123"))
        token = create_access_token({"_id": "uid-1", "email": "chat@example.com"})
        self.stores.create_session("chat@example.com", token)

        fake_chunks = [SimpleNamespace(text="Hello "), SimpleNamespace(text="world!")]
        with patch("app.api.routes.chat.generate_chat_stream", return_value=iter(fake_chunks)):
            res = self.client.post(
                "/chat-stream",
                json={"message": "Say hello in bullet points"},
                headers={"Authorization": f"Bearer {token}"},
            )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.text, "Hello world!")
        self.assertEqual(len(self.stores.chats), 1)
        self.assertEqual(self.stores.chats[0]["response"], "Hello world!")

        with patch.dict(os.environ, {"MAX_REQUESTS": "1"}):
            limited = self.client.post(
                "/chat-stream",
                json={"message": "Second message"},
                headers={"Authorization": f"Bearer {token}"},
            )
            self.assertEqual(limited.status_code, 429)


if __name__ == "__main__":
    unittest.main()
