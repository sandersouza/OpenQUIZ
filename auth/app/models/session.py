from datetime import datetime, timedelta
import secrets
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class UserSession:
    def __init__(
        self,
        user_id: str,
        session_token: str = None,
        expires_at: datetime = None,
        created_at: datetime = None,
    ):
        self.session_token = session_token or secrets.token_urlsafe(64)
        self.user_id = user_id
        self.created_at = created_at or datetime.utcnow()
        self.expires_at = expires_at or (datetime.utcnow() + timedelta(days=7))

    def is_valid(self) -> bool:
        return datetime.utcnow() < self.expires_at

    @staticmethod
    def verify_password(plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)

    @staticmethod
    def get_password_hash(password: str) -> str:
        return pwd_context.hash(password)