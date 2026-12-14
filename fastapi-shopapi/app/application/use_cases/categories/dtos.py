from dataclasses import dataclass

from app.domain.entities.category import Category


@dataclass
class CategoryView:
    category: Category
    total_products: int
