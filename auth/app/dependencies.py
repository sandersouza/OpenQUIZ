from fastapi import Depends
from .database import get_database
from .repositories.mongo_repository import MongoUserRepository
from .services.auth_service import AuthService

async def get_repository():
    db = get_database()
    return MongoUserRepository(db)

async def get_auth_service(repo: MongoUserRepository = Depends(get_repository)):
    return AuthService(repo)