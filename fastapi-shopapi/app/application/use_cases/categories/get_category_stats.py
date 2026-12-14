from app.domain.repositories.category_repository import CategoryRepository
from app.domain.repositories.product_repository import ProductRepository
from app.domain.value_objects import (
    CategoryStats,
    CategoryStatsDetail,
)


class GetCategoryStatsUseCase:
    def __init__(
        self,
        categories: CategoryRepository,
        products: ProductRepository,
    ) -> None:
        self.categories = categories
        self.products = products

    def execute(self) -> CategoryStats:
        categorias = sorted(
            self.categories.list_all(),
            key=lambda category: category.name,
        )
        detalle = [
            CategoryStatsDetail(
                id=category.id,
                name=category.name,
                num_products=self.products.count_active_by_category(
                    category.id
                ),
                is_active=category.is_active,
            )
            for category in categorias
        ]
        return CategoryStats(
            total=len(categorias),
            active=sum(
                1 for category in categorias if category.is_active
            ),
            inactive=sum(
                1 for category in categorias if not category.is_active
            ),
            detail=detalle,
        )
