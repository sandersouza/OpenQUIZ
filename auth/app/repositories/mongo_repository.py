from .base_repository import BaseRepository
from pymongo.database import Database
from typing import Optional, Dict
from bson import ObjectId


class MongoUserRepository(BaseRepository):
    def __init__(self, db: Database):
        self.collection = db["users"]
        self.sessions_collection = db["sessions"]

    async def create_user(self, user_data: dict) -> str:
        result = await self.collection.insert_one(user_data)
        return str(result.inserted_id)

    async def find_user_by_username(self, username: str) -> Optional[Dict]:
        return await self.collection.find_one({"username": username})

    async def find_user_by_email(self, email: str) -> Optional[Dict]:
        return await self.collection.find_one({"email": email})

    async def find_user_by_id(self, user_id: str) -> Optional[Dict]:
        return await self.collection.find_one({"_id": ObjectId(user_id)})
    
    async def create_session(self, session_data: dict) -> str:
        result = await self.sessions_collection.insert_one(session_data)
        return str(result.inserted_id)

    async def find_session_by_token(self, token: str) -> Optional[Dict]:
        return await self.sessions_collection.find_one({"session_token": token})

    async def delete_session(self, token: str) -> bool:
        result = await self.sessions_collection.delete_one({"session_token": token})
        return result.deleted_count > 0