"""Station preparation ticket entity for UC #8 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from .fulfillment_enums import KitchenStation, TicketState


@dataclass
class PrepTicket:
    """Represents a single kitchen station ticket split from a customer order."""

    order_id: str
    hub_id: str
    menu_item_id: str
    item_name: str
    quantity: int
    station: KitchenStation
    state: TicketState = TicketState.PENDING
    cook_id: str | None = None
    ticket_id: str = field(default_factory=lambda: f"TKT-{uuid4().hex[:8].upper()}")
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: datetime | None = None

    def start(self, cook_id: str) -> None:
        if self.state is not TicketState.PENDING:
            raise ValueError(f"Ticket {self.ticket_id} is already {self.state.value}")
        self.cook_id = cook_id
        self.state = TicketState.IN_PREPARATION

    def complete(self) -> None:
        if self.state is not TicketState.IN_PREPARATION:
            raise ValueError(f"Ticket {self.ticket_id} must be IN_PREPARATION to complete")
        self.state = TicketState.COOKED
        self.completed_at = datetime.now(timezone.utc)

    def archive(self) -> None:
        if self.state is not TicketState.COOKED:
            raise ValueError(f"Ticket {self.ticket_id} must be COOKED before archiving")
        self.state = TicketState.ARCHIVED
