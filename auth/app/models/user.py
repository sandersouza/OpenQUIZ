from datetime import datetime
from typing import Optional

class User:
    def __init__(
        self,
        username: str,
        email: str,
        hashed_password: str,
        id: str = None,
        created_at: datetime = None,
        updated_at: datetime = None,
    ):
        self.id = id
        self.username = username
        self.email = email
        self.hashed_password = hashed_password
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()