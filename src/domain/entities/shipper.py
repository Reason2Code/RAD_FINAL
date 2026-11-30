"""Contract delivery shipper entity for UC #10 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from .money import money


@dataclass
class Shipper:
    """Represents a contract delivery driver operating near a hub."""

    shipper_id: str
    full_name: str
    phone_number: str
    vehicle_plate: str
    latitude: float
    longitude: float
    is_available: bool = True
    shift_locked: bool = False
    daily_cash_balance: Decimal = money(0)

    def can_accept_job(self) -> bool:
        return self.is_available and not self.shift_locked

    def credit_cod(self, amount: Decimal) -> None:
        val = money(amount)
        if val < money(0):
            raise ValueError("COD collection amount cannot be negative")
        self.daily_cash_balance = money(self.daily_cash_balance + val)

    def clear_cash_balance(self, remitted_amount: Decimal) -> None:
        remitted = money(remitted_amount)
        if remitted != self.daily_cash_balance:
            raise ValueError(
                f"Remitted cash ({remitted}) does not match expected ledger ({self.daily_cash_balance})"
            )
        self.daily_cash_balance = money(0)
        self.shift_locked = False
