"""Dispatch offer DTO for UC #10 shipper presentation (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DispatchOfferDTO:
    assignment_id: str
    order_id: str
    hub_id: str
    expected_qr_code: str
    cod_amount_vnd: float
    status: str
    shipper_id: str | None = None
    failed_attempts: int = 0
