"""Kitchen Display System controller for UC #8 (author: 524H0023)."""
from __future__ import annotations

from ..domain.entities.fulfillment_enums import KitchenStation
from ..domain.entities.kitchen_order import KitchenOrder
from ..domain.services.kitchen_service import KitchenFulfillmentService
from .station_ticket_dto import StationTicketDTO


class KitchenOrderController:
    """Use-case facade for UC #8: Prepare an Order and Mark It Ready (KDS)."""

    def __init__(self, service: KitchenFulfillmentService):
        self.service = service

    def ingest_order(self, order_id: str, capacity_already_reserved: bool = False) -> KitchenOrder:
        return self.service.ingest_placed_order(
            order_id, capacity_already_reserved=capacity_already_reserved
        )

    def list_active_orders(self, hub_id: str) -> list[KitchenOrder]:
        return self.service.list_active_kitchen_orders(hub_id)

    def get_station_queue(self, hub_id: str, station: KitchenStation) -> list[StationTicketDTO]:
        tickets = self.service.get_station_queue(hub_id, station)
        return [
            StationTicketDTO(
                ticket_id=t.ticket_id,
                order_id=t.order_id,
                hub_id=t.hub_id,
                menu_item_id=t.menu_item_id,
                item_name=t.item_name,
                quantity=t.quantity,
                station=t.station.value,
                state=t.state.value,
                cook_id=t.cook_id,
            )
            for t in tickets
        ]

    def start_item_prep(self, ticket_id: str, cook_id: str) -> StationTicketDTO:
        ticket = self.service.start_item_preparation(ticket_id, cook_id)
        return StationTicketDTO(
            ticket_id=ticket.ticket_id,
            order_id=ticket.order_id,
            hub_id=ticket.hub_id,
            menu_item_id=ticket.menu_item_id,
            item_name=ticket.item_name,
            quantity=ticket.quantity,
            station=ticket.station.value,
            state=ticket.state.value,
            cook_id=ticket.cook_id,
        )

    def complete_item_prep(self, ticket_id: str) -> StationTicketDTO:
        ticket = self.service.complete_item_preparation(ticket_id)
        return StationTicketDTO(
            ticket_id=ticket.ticket_id,
            order_id=ticket.order_id,
            hub_id=ticket.hub_id,
            menu_item_id=ticket.menu_item_id,
            item_name=ticket.item_name,
            quantity=ticket.quantity,
            station=ticket.station.value,
            state=ticket.state.value,
            cook_id=ticket.cook_id,
        )

    def mark_order_ready(self, order_id: str, rack_slot: str) -> KitchenOrder:
        return self.service.mark_order_ready(order_id, rack_slot)

    def toggle_item_stockout(self, menu_item_id: str) -> bool:
        return self.service.report_ingredient_stockout(menu_item_id)
