from abc import ABC, abstractmethod
from typing import Optional

class BaseRepository(ABC):
    @abstractmethod
    def create_user(self, user_data: dict):
        pass

    @abstractmethod
    def find_user_by_username(self, username: str) -> Optional[dict]:
        pass

    @abstractmethod
    def find_user_by_email(self, email: str) -> Optional[dict]:
        pass

    @abstractmethod
    def find_user_by_id(self, user_id: str) -> Optional[dict]:
        pass

    @abstractmethod
    async def create_session(self, session_data: dict) -> str:
        pass

    @abstractmethod
    async def find_session_by_token(self, token: str) -> Optional[dict]:
        pass

    @abstractmethod
    async def delete_session(self, token: str) -> bool:
        pass