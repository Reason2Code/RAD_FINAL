"""Station ticket DTO for UC #8 KDS presentation (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class StationTicketDTO:
    ticket_id: str
    order_id: str
    hub_id: str
    menu_item_id: str
    item_name: str
    quantity: int
    station: str
    state: str
    cook_id: str | None = None
