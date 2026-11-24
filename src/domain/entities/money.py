"""Money helpers and pricing constants for UC #3 (author: 524H0003)."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

MONEY = Decimal("0.01")
DELIVERY_BASE_VND = Decimal("15000")
DELIVERY_PER_KM_VND = Decimal("5000")
COD_LIMIT_VND = Decimal("500000")
HUB_BUSY_THRESHOLD = Decimal("0.90")


def money(value: Decimal | int | str) -> Decimal:
    """Round a monetary value to two decimal places."""
    return Decimal(str(value)).quantize(MONEY, rounding=ROUND_HALF_UP)
