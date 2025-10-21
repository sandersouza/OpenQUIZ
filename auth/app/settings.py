import os
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

class Settings:
    rate_limit_times = int(os.getenv("rate_limit_times", "5"))
    rate_limit_seconds = int(os.getenv("rate_limit_seconds", "60"))
    database_url = os.getenv("database_url", "mongodb://localhost:27017")
    database_name = os.getenv("database_name", "auth_db")
    cookie_name: str = os.getenv("cookie_name", "session") 
    session_expire_minutes: int = int(os.getenv("session_expire_minutes", "30"))
    cookie_secure: bool = os.getenv("cookie_secure", "False").lower() == "true"

settings = Settings()