"""In-memory order repository for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.order_aggregate import Order


@dataclass
class InMemoryOrderRepository:
    orders: dict[str, Order] = field(default_factory=dict)

    def save(self, order: Order) -> str:
        self.orders[order.order_id] = order
        return order.order_id

    def find_by_id(self, order_id: str) -> Order | None:
        return self.orders.get(order_id)

    def list_by_hub(self, hub_id: str) -> list[Order]:
        return [o for o in self.orders.values() if o.hub_id == hub_id]

    def list_all(self) -> list[Order]:
        return list(self.orders.values())
