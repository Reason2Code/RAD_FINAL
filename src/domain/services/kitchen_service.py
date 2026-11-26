"""Kitchen fulfillment domain service for UC #8 (author: 524H0023)."""
from __future__ import annotations

from ...data_access.repositories.repository_bundle import RepositoryBundle
from ..entities.fulfillment_enums import KitchenStation
from ..entities.kitchen_order import KitchenOrder
from ..entities.order_enums import OrderState
from ..entities.prep_ticket import PrepTicket


class KitchenFulfillmentService:
    """Manages KDS station routing, preparation lifecycle, stockouts, and 90% load throttling."""

    def __init__(self, repositories: RepositoryBundle):
        self.repos = repositories

    def ingest_placed_order(self, order_id: str, capacity_already_reserved: bool = False) -> KitchenOrder:
        """Accepts a PLACED order into the hub KDS, enforcing the 90% capacity throttle."""
        order = self.repos.orders.find_by_id(order_id)
        if order is None:
            raise ValueError(f"Order {order_id} not found")
        if order.state is not OrderState.PLACED:
            raise ValueError(f"Order {order_id} must be PLACED to enter KDS (got {order.state.value})")

        hub = self.repos.hubs.find_by_id(order.hub_id)
        if hub is None:
            raise ValueError(f"Hub {order.hub_id} not found")
        if not capacity_already_reserved and hub.is_busy():
            raise ValueError(
                f"Hub {hub.hub_id} is BUSY (>=90% capacity: {hub.active_orders}/{hub.capacity}); "
                "order throttled"
            )

        order.confirm()
        tickets = [
            PrepTicket(
                order_id=order.order_id,
                hub_id=order.hub_id,
                menu_item_id=item.menu_item_id,
                item_name=item.name,
                quantity=item.quantity,
                station=self.repos.kitchen.station_for_item(item.menu_item_id, item.name),
            )
            for item in order.items
        ]
        kitchen_order = KitchenOrder(order_id=order.order_id, hub_id=order.hub_id, tickets=tickets)
        self.repos.kitchen.save_kitchen_order(kitchen_order)
        self.repos.orders.save(order)
        return kitchen_order

    def list_active_kitchen_orders(self, hub_id: str) -> list[KitchenOrder]:
        return [
            ko
            for ko in self.repos.kitchen.kitchen_orders.values()
            if ko.hub_id == hub_id and ko.rack_slot is None
        ]

    def get_station_queue(self, hub_id: str, station: KitchenStation) -> list[PrepTicket]:
        return self.repos.kitchen.list_station_queue(hub_id, station)

    def start_item_preparation(self, ticket_id: str, cook_id: str) -> PrepTicket:
        ticket = self.repos.kitchen.find_ticket(ticket_id)
        if ticket is None:
            raise ValueError(f"PrepTicket {ticket_id} not found")
        ticket.start(cook_id)

        order = self.repos.orders.find_by_id(ticket.order_id)
        if order and order.state in (OrderState.PLACED, OrderState.CONFIRMED):
            order.start_preparing()
            self.repos.orders.save(order)
        return ticket

    def complete_item_preparation(self, ticket_id: str) -> PrepTicket:
        ticket = self.repos.kitchen.find_ticket(ticket_id)
        if ticket is None:
            raise ValueError(f"PrepTicket {ticket_id} not found")
        ticket.complete()
        return ticket

    def mark_order_ready(self, order_id: str, rack_slot: str) -> KitchenOrder:
        """Assigns pickup rack slot, generates QR code, and transitions order to READY_FOR_PICKUP."""
        order = self.repos.orders.find_by_id(order_id)
        kitchen_order = self.repos.kitchen.find_kitchen_order(order_id)
        if order is None or kitchen_order is None:
            raise ValueError(f"Kitchen order {order_id} not found")

        kitchen_order.assign_rack(rack_slot)
        order.mark_ready_for_pickup()
        self.repos.orders.save(order)

        hub = self.repos.hubs.find_by_id(order.hub_id)
        if hub:
            hub.release_capacity()
            self.repos.hubs.save(hub)
        return kitchen_order

    def report_ingredient_stockout(self, menu_item_id: str) -> bool:
        """86-es a depleted menu item across the catalog in real time (Assumption A-06)."""
        self.repos.menu_items.set_availability(menu_item_id, False)
        return self.repos.menu_items.is_available(menu_item_id)
