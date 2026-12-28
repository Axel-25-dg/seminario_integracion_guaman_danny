from abc import ABC, abstractmethod
from typing import Any

from app.domain.entities.user import User


class TokenService(ABC):
    @abstractmethod
    def create_access_token(self, user: User) -> str: ...

    @abstractmethod
    def create_refresh_token(self, user: User) -> str: ...

    @abstractmethod
    def decode(self, token: str) -> dict[str, Any]: ...
