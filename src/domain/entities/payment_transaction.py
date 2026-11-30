"""Payment transaction entity for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .order_enums import PaymentMethod, PaymentState


@dataclass
class PaymentTransaction:
    order_id: str
    method: PaymentMethod
    amount: Decimal
    state: PaymentState = PaymentState.PENDING
    gateway_reference: str | None = None
    transaction_id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
