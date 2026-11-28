"""Kitchen order staging aggregate for UC #8 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

from .fulfillment_enums import TicketState
from .prep_ticket import PrepTicket


@dataclass
class KitchenOrder:
    """Tracks station tickets and pickup rack allocation for one order at a hub."""

    order_id: str
    hub_id: str
    tickets: list[PrepTicket] = field(default_factory=list)
    rack_slot: str | None = None
    qr_code: str | None = None
    ready_at: datetime | None = None

    def all_tickets_cooked(self) -> bool:
        return bool(self.tickets) and all(
            t.state in (TicketState.COOKED, TicketState.ARCHIVED) for t in self.tickets
        )

    def assign_rack(self, rack_slot: str) -> str:
        if not self.all_tickets_cooked():
            raise ValueError("Cannot assign rack slot while station tickets are still pending")
        if not rack_slot.strip():
            raise ValueError("Rack slot code is required")
        self.rack_slot = rack_slot.strip().upper()
        self.qr_code = f"QR-{self.hub_id}-{self.order_id[:8].upper()}-{self.rack_slot}"
        self.ready_at = datetime.now(timezone.utc)
        for ticket in self.tickets:
            if ticket.state is TicketState.COOKED:
                ticket.archive()
        return self.qr_code
