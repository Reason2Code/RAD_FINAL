"""Voucher entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from .money import money


@dataclass
class Voucher:
    code: str
    discount_type: str  # PERCENTAGE | FIXED_AMOUNT
    discount_value: Decimal
    applicable_brand_ids: set[str] = field(default_factory=set)
    min_spend: Decimal = money(0)
    max_usage: int = 100
    current_usage: int = 0
    valid: bool = True

    def is_valid_for(self, food_subtotal: Decimal, brand_ids: set[str]) -> bool:
        if not self.valid or self.current_usage >= self.max_usage:
            return False
        if food_subtotal < self.min_spend:
            return False
        return not self.applicable_brand_ids or bool(self.applicable_brand_ids & brand_ids)

    def discount_for(self, food_subtotal: Decimal) -> Decimal:
        if self.discount_type == "PERCENTAGE":
            return money(food_subtotal * self.discount_value / Decimal("100"))
        return min(money(self.discount_value), food_subtotal)

    def redeem(self) -> None:
        if self.current_usage >= self.max_usage:
            raise ValueError("Voucher usage limit reached")
        self.current_usage += 1
