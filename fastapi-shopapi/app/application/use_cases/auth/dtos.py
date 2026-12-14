from dataclasses import dataclass

from app.domain.entities.user import User


@dataclass
class AuthResult:
    user: User
    access: str
    refresh: str
