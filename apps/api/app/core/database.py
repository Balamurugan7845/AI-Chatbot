"""MongoDB connection and collection initialization."""

from typing import Optional
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import ConnectionFailure
from pymongo.server_api import ServerApi

from app.core.config import settings

client: Optional[MongoClient] = None
db: Optional[Database] = None
users: Optional[Collection] = None
chats: Optional[Collection] = None
blacklist: Optional[Collection] = None
sessions: Optional[Collection] = None


def init_db() -> None:
    """Connect to MongoDB and ensure required collection indexes exist."""
    global client, db, users, chats, blacklist, sessions

    if settings.TESTING:
        return

    if not settings.MONGO_URI:
        raise ValueError("MONGO_URI missing in environment")

    try:
        client = MongoClient(
            settings.MONGO_URI,
            server_api=ServerApi("1"),
            serverSelectionTimeoutMS=10000,
            connectTimeoutMS=10000,
            maxPoolSize=50,
            retryWrites=True,
            tls=True,
        )
        client.admin.command("ping")
        print("MongoDB connected")
    except ConnectionFailure as e:
        print("MongoDB connection failed:", str(e))
        raise

    db = client[settings.DB_NAME]
    users = db["users"]
    chats = db["chats"]
    blacklist = db["blacklist"]
    sessions = db["sessions"]

    create_indexes()


def create_indexes() -> None:
    """Create MongoDB indexes for users, chats, blacklist, and sessions."""
    if users is None or chats is None or blacklist is None or sessions is None:
        return

    users.create_index([("email", 1)], unique=True)
    chats.create_index([("user", 1)])
    chats.create_index([("created_at", -1)])

    blacklist.create_index([("token", 1)], unique=True)
    blacklist.create_index([("created_at", 1)], expireAfterSeconds=86400)

    sessions.create_index("email", unique=True)
    print("Indexes ensured")


init_db()
