"""In-memory kitchen repository for UC #8 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.fulfillment_enums import KitchenStation, TicketState
from ...domain.entities.kitchen_order import KitchenOrder
from ...domain.entities.prep_ticket import PrepTicket


@dataclass
class InMemoryKitchenRepository:
    """Stores kitchen orders and station preparation tickets in memory."""

    kitchen_orders: dict[str, KitchenOrder] = field(default_factory=dict)
    tickets: dict[str, PrepTicket] = field(default_factory=dict)
    item_station_map: dict[str, KitchenStation] = field(default_factory=dict)

    def save_kitchen_order(self, kitchen_order: KitchenOrder) -> str:
        self.kitchen_orders[kitchen_order.order_id] = kitchen_order
        for ticket in kitchen_order.tickets:
            self.tickets[ticket.ticket_id] = ticket
        return kitchen_order.order_id

    def find_kitchen_order(self, order_id: str) -> KitchenOrder | None:
        return self.kitchen_orders.get(order_id)

    def find_ticket(self, ticket_id: str) -> PrepTicket | None:
        return self.tickets.get(ticket_id)

    def list_station_queue(self, hub_id: str, station: KitchenStation) -> list[PrepTicket]:
        return [
            t
            for t in self.tickets.values()
            if t.hub_id == hub_id
            and t.station is station
            and t.state in (TicketState.PENDING, TicketState.IN_PREPARATION)
        ]

    def station_for_item(self, menu_item_id: str, item_name: str = "") -> KitchenStation:
        if menu_item_id in self.item_station_map:
            return self.item_station_map[menu_item_id]
        lowered = item_name.lower()
        if any(k in lowered for k in ("pho", "phở", "soup", "bun", "bún", "broth")):
            return KitchenStation.BROTH
        if any(k in lowered for k in ("grill", "bbq", "thit nuong", "steak", "chicken")):
            return KitchenStation.GRILL
        return KitchenStation.ASSEMBLY
