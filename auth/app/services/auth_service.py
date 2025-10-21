from fastapi import HTTPException
from datetime import datetime
from typing import Optional

from ..repositories.mongo_repository import MongoUserRepository
from ..models.session import UserSession


class AuthService:
    def __init__(self, repo: MongoUserRepository):
        self.repo = repo

    async def register_user(self, username: str, email: str, password: str) -> str:
        """Register a new user. Returns user ID."""

        if await self.repo.find_user_by_username(username):
            raise HTTPException(status_code=400, detail="Username already taken")

        if await self.repo.find_user_by_email(email):
            raise HTTPException(status_code=400, detail="Email already registered")

        hashed_password = UserSession.get_password_hash(password)

        user_data = {
            "username": username,
            "email": email,
            "hashed_password": hashed_password,
            "created_at": datetime.now,
            "updated_at": datetime.now
        }

        return await self.repo.create_user(user_data)

    async def login_user(self, username: str, password: str) -> tuple[str, str]:
        """
        Authenticate user and create session.
        Returns (session_token, user_id)
        """
        user = await self.repo.find_user_by_username(username)
        if not user or not UserSession.verify_password(password, user["hashed_password"]):
            raise HTTPException(status_code=401, detail="Invalid credentials")

        session = UserSession(user_id=str(user["_id"]))
        session_data = {
            "session_token": session.session_token,
            "user_id": session.user_id,
            "expires_at": session.expires_at,
            "created_at": session.created_at,
        }
        await self.repo.create_session(session_data)

        return session.session_token, str(user["_id"])

    async def get_current_user(self, session_token: str) -> Optional[dict]:
        """Get user from active session."""
        if not session_token:
            return None

        session = await self.repo.find_session_by_token(session_token)
        if not session:
            return None

        if datetime.utcnow() > session["expires_at"].replace(tzinfo=None):
            await self.repo.delete_session(session_token)
            return None

        user = await self.repo.find_user_by_id(session["user_id"])
        return user if user else None

    async def logout_user(self, session_token: str) -> bool:
        """Invalidate session."""
        if session_token:
            return await self.repo.delete_session(session_token)
        return False