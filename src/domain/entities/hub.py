"""Kitchen hub entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .money import HUB_BUSY_THRESHOLD


@dataclass
class Hub:
    hub_id: str
    name: str
    district: str
    latitude: float
    longitude: float
    capacity: int = 30
    active_orders: int = 0

    def utilization(self) -> Decimal:
        return Decimal(self.active_orders) / Decimal(self.capacity)

    def is_busy(self) -> bool:
        return self.utilization() >= HUB_BUSY_THRESHOLD

    def reserve_capacity(self) -> None:
        if self.is_busy():
            raise ValueError("Hub is BUSY: active orders reached 90% capacity")
        self.active_orders += 1

    def release_capacity(self) -> None:
        if self.active_orders > 0:
            self.active_orders -= 1
