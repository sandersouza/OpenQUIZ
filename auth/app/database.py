from motor.motor_asyncio import AsyncIOMotorClient
from .settings import settings

client: AsyncIOMotorClient = None

def get_database():
    return client[settings.database_name]

async def connect_to_mongo():
    global client
    client = AsyncIOMotorClient(settings.database_url)

async def close_mongo_connection():
    global client
    if client:
        client.close()