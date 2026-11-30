"""Delivery assignment entity for UC #10 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .fulfillment_enums import DeliveryStatus
from .money import money


@dataclass
class DeliveryAssignment:
    """Tracks pickup custody, transit GPS, drop-off proof, and failure retries."""

    order_id: str
    hub_id: str
    expected_qr_code: str
    cod_amount: Decimal = money(0)
    shipper_id: str | None = None
    status: DeliveryStatus = DeliveryStatus.PENDING_DISPATCH
    failed_contact_attempts: int = 0
    failure_reason: str | None = None
    proof_of_delivery: str | None = None
    last_latitude: float | None = None
    last_longitude: float | None = None
    assignment_id: str = field(default_factory=lambda: f"DEL-{uuid4().hex[:8].upper()}")
    picked_up_at: datetime | None = None
    completed_at: datetime | None = None

    def assign_shipper(self, shipper_id: str) -> None:
        if self.status is not DeliveryStatus.PENDING_DISPATCH:
            raise ValueError("Delivery assignment is already assigned or closed")
        self.shipper_id = shipper_id
        self.status = DeliveryStatus.ASSIGNED

    def confirm_pickup(self, shipper_id: str, scanned_qr: str) -> None:
        if self.status is not DeliveryStatus.ASSIGNED:
            raise ValueError("Delivery must be ASSIGNED before pickup")
        if self.shipper_id != shipper_id:
            raise ValueError("Shipper ID mismatch during QR custody handoff")
        if scanned_qr.strip() != self.expected_qr_code:
            raise ValueError("Invalid rack QR code scanned")
        self.status = DeliveryStatus.IN_TRANSIT
        self.picked_up_at = datetime.now(timezone.utc)

    def update_location(self, latitude: float, longitude: float) -> None:
        if self.status is not DeliveryStatus.IN_TRANSIT:
            raise ValueError("GPS updates are only valid while IN_TRANSIT")
        self.last_latitude = latitude
        self.last_longitude = longitude

    def confirm_delivered(self, proof_of_delivery: str) -> None:
        if self.status is not DeliveryStatus.IN_TRANSIT:
            raise ValueError("Delivery must be IN_TRANSIT to confirm drop-off")
        if not proof_of_delivery.strip():
            raise ValueError("Proof of delivery (signature or OTP) is required")
        self.proof_of_delivery = proof_of_delivery.strip()
        self.status = DeliveryStatus.DELIVERED
        self.completed_at = datetime.now(timezone.utc)

    def record_failed_attempt(self, reason: str) -> bool:
        if self.status is not DeliveryStatus.IN_TRANSIT:
            raise ValueError("Delivery must be IN_TRANSIT to log a failed attempt")
        self.failed_contact_attempts += 1
        self.failure_reason = reason.strip() or "Customer unreachable"
        if self.failed_contact_attempts >= 3:
            self.status = DeliveryStatus.FAILED_DELIVERY
            self.completed_at = datetime.now(timezone.utc)
            return True
        return False
