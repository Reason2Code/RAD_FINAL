"""Cash-on-Delivery ledger entry entity for UC #10 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .money import money


@dataclass
class CashLedgerEntry:
    """Immutable financial record for COD collections and shift-end remittances."""

    shipper_id: str
    order_id: str
    amount_vnd: Decimal
    entry_type: str  # "COLLECTION" or "RECONCILIATION"
    receipt_code: str = field(default_factory=lambda: f"RCPT-{uuid4().hex[:8].upper()}")
    entry_id: str = field(default_factory=lambda: f"LED-{uuid4().hex[:8].upper()}")
    recorded_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self) -> None:
        self.amount_vnd = money(self.amount_vnd)
        if self.entry_type not in ("COLLECTION", "RECONCILIATION"):
            raise ValueError("entry_type must be COLLECTION or RECONCILIATION")
