from dataclasses import dataclass

from app.domain.entities.user import User


@dataclass
class UserView:
    user: User
    num_orders: int
