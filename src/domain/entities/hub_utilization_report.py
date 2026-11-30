"""Hub capacity utilization report value object for UC #16 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal


@dataclass
class HubUtilizationReport:
    hub_id: str
    hub_name: str
    district: str
    active_orders: int
    max_capacity: int
    period_order_count: int
    utilization_percent: Decimal
    is_busy: bool
    generated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
