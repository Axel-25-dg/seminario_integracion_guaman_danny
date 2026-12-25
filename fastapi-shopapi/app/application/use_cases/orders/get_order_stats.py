from decimal import Decimal

from app.domain.entities.order import ORDER_STATUS_CHOICES
from app.domain.repositories.order_repository import OrderRepository
from app.domain.value_objects import OrderStats


class GetOrderStatsUseCase:
    def __init__(self, orders: OrderRepository) -> None:
        self.orders = orders

    def execute(self) -> OrderStats:
        todas = self.orders.list_all()
        total_revenue = float(
            sum((o.total for o in todas), start=Decimal("0"))
        )
        by_status = {
            status: sum(1 for o in todas if o.status == status)
            for status in ORDER_STATUS_CHOICES
        }
        return OrderStats(
            total_orders=len(todas),
            total_revenue=total_revenue,
            by_status=by_status,
        )
