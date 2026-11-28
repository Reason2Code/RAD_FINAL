"""NiceGUI touchscreen view for UC #8 Kitchen Display System (author: 524H0023)."""
from __future__ import annotations

from typing import Callable

from nicegui import ui

from ..controllers.kitchen_controller import KitchenOrderController
from ..domain.entities.fulfillment_enums import KitchenStation


class KitchenDisplayView:
    """Presentation class for Hub Kitchen Staff KDS using NiceGUI (strictly calls Controller)."""

    def __init__(
        self,
        controller: KitchenOrderController,
        hub_id: str = "HUB-001",
        on_order_ready: Callable[[str], None] | None = None,
    ):
        self.controller = controller
        self.hub_id = hub_id
        self.on_order_ready = on_order_ready
        self.active_station = KitchenStation.BROTH
        self._queue_container = None
        self._staging_container = None

    def build(self) -> None:
        with ui.card().classes("w-full max-w-4xl mx-auto p-4"):
            ui.label(f"SaigonBite Kitchen Display System — {self.hub_id}").classes(
                "text-2xl font-bold"
            )
            with ui.row().classes("gap-2 my-2"):
                for station in KitchenStation:
                    ui.button(
                        station.value,
                        on_click=lambda s=station: self._select_station(s),
                    )

            self._queue_container = ui.column().classes("w-full gap-3 mt-2")
            self._render_queue()

            ui.separator().classes("my-4")
            ui.label("Order Staging & Rack Assignment").classes("text-lg font-semibold")
            self._staging_container = ui.column().classes("w-full gap-2 mt-1")
            self._render_staging()

    def _select_station(self, station: KitchenStation) -> None:
        self.active_station = station
        self._render_queue()

    def _render_queue(self) -> None:
        if self._queue_container is None:
            return
        self._queue_container.clear()
        tickets = self.controller.get_station_queue(self.hub_id, self.active_station)
        with self._queue_container:
            if not tickets:
                ui.label(f"No pending tickets at {self.active_station.value} station.").classes(
                    "text-gray-500"
                )
                return
            for ticket in tickets:
                with ui.card().classes("w-full p-3"):
                    ui.label(
                        f"[{ticket.ticket_id}] Order {ticket.order_id} — "
                        f"{ticket.quantity}x {ticket.item_name} ({ticket.state})"
                    ).classes("font-medium")
                    with ui.row().classes("gap-2 mt-1"):
                        ui.button(
                            "Start Prep",
                            on_click=lambda tid=ticket.ticket_id: self._start_ticket(tid),
                        )
                        ui.button(
                            "Mark Cooked",
                            on_click=lambda tid=ticket.ticket_id: self._complete_ticket(tid),
                        ).props("color=positive")
                        ui.button(
                            "Out of Stock (86)",
                            on_click=lambda mid=ticket.menu_item_id: self._toggle_stockout(mid),
                        ).props("outline color=negative")

    def _render_staging(self) -> None:
        if self._staging_container is None:
            return
        self._staging_container.clear()
        active_orders = self.controller.list_active_orders(self.hub_id)
        with self._staging_container:
            if not active_orders:
                ui.label("No active orders waiting for rack staging.").classes("text-gray-500")
                return
            for ko in active_orders:
                ready_flag = "ALL COOKED" if ko.all_tickets_cooked() else "COOKING"
                with ui.row().classes("w-full items-center justify-between gap-2 p-2 border rounded"):
                    ui.label(f"Order {ko.order_id} ({ready_flag})").classes("font-medium")
                    rack_input = ui.input("Rack Slot", value="RACK-A1").classes("w-32")
                    ui.button(
                        "Mark Order Ready",
                        on_click=lambda oid=ko.order_id, ri=rack_input: self._mark_ready(
                            oid, ri.value
                        ),
                    )

    def _start_ticket(self, ticket_id: str) -> None:
        try:
            self.controller.start_item_prep(ticket_id, cook_id="COOK-01")
            ui.notify(f"Started prep on {ticket_id}", type="positive")
            self._render_queue()
            self._render_staging()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _complete_ticket(self, ticket_id: str) -> None:
        try:
            self.controller.complete_item_prep(ticket_id)
            ui.notify(f"Ticket {ticket_id} cooked", type="positive")
            self._render_queue()
            self._render_staging()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _toggle_stockout(self, menu_item_id: str) -> None:
        self.controller.toggle_item_stockout(menu_item_id)
        ui.notify(f"Item {menu_item_id} marked Out of Stock (86)", type="warning")

    def _mark_ready(self, order_id: str, rack_slot: str) -> None:
        try:
            kitchen_order = self.controller.mark_order_ready(order_id, rack_slot)
            if self.on_order_ready is not None:
                self.on_order_ready(order_id)
            ui.notify(
                f"Order staged at {kitchen_order.rack_slot} (QR: {kitchen_order.qr_code})",
                type="positive",
            )
            self._render_queue()
            self._render_staging()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")
