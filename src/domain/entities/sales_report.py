"""Aggregated sales and revenue report value object for UC #16 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal, ROUND_HALF_UP

from .money import money
from .report_enums import ReportGenerationState


@dataclass
class SalesReport:
    hub_id: str | None = None
    brand_id: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    total_orders: int = 0
    fulfilled_or_placed_orders: int = 0
    cancelled_or_failed_orders: int = 0
    gross_food_subtotal: Decimal = money(0)
    total_delivery_fees: Decimal = money(0)
    total_voucher_discounts: Decimal = money(0)
    net_revenue: Decimal = money(0)
    revenue_by_brand: dict[str, Decimal] = field(default_factory=dict)
    quantity_by_item: dict[str, int] = field(default_factory=dict)
    state: ReportGenerationState = ReportGenerationState.REPORT_RENDERED
    generated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def cancellation_rate_percent(self) -> Decimal:
        if self.total_orders == 0:
            return Decimal("0.00")
        ratio = (Decimal(self.cancelled_or_failed_orders) * Decimal("100")) / Decimal(
            self.total_orders
        )
        return ratio.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
