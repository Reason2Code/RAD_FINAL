"""Thin shim — delegates to the unified SaigonBite app (src.presentation.app)."""
from __future__ import annotations

import src.presentation.app  # noqa: F401 - registers all unified 6-UC NiceGUI routes
from nicegui import ui

if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title="SaigonBite", port=8093, host="127.0.0.1", show=False,
           storage_secret="saigonbite-rbac-session-secret")


class FulfillmentApp:
    """Composes seeded repositories, controllers, and NiceGUI views for live demo."""

    def __init__(self) -> None:
        self.repos = self._seed_repositories()
        self.kitchen_service = KitchenFulfillmentService(self.repos)
        self.cash_service = CashLedgerService(self.repos)
        self.dispatch_service = DeliveryDispatchService(self.repos, self.cash_service)
        self.kitchen_controller = KitchenOrderController(self.kitchen_service)
        self.delivery_controller = ShipperDeliveryController(
            self.dispatch_service, self.cash_service
        )

    def _seed_repositories(self) -> RepositoryBundle:
        repos = RepositoryBundle(
            customers=InMemoryCustomerRepository(),
            hubs=InMemoryHubRepository(),
            menu_items=InMemoryMenuRepository(),
            orders=InMemoryOrderRepository(),
            vouchers=InMemoryVoucherRepository(),
        )
        repos.hubs.save(Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, 30, 5))
        repos.deliveries.save_shipper(
            Shipper("SHP-001", "Le Minh Tuan", "0909888777", "59X3-123.45", 10.7780, 106.7015)
        )

        order = Order(
            customer_id="CUST-DEMO-01",
            hub_id="HUB-001",
            address=CustomerAddress("123 Le Loi", "District 1", AddressType.HOME),
            distance_km=Decimal("2.5"),
        )
        order.add_item(CartItem("MI-001", "BR-001", "Pho Bo Dac Biet", Decimal("75000"), 2))
        order.add_item(CartItem("MI-002", "BR-002", "Banh Mi Thit Nuong", Decimal("45000"), 1))
        order.attach_payment(
            PaymentTransaction(
                order_id=order.order_id,
                method=PaymentMethod.COD,
                amount=order.grand_total(),
                state=PaymentState.COD_PENDING,
            )
        )
        order.mark_placed()
        repos.orders.save(order)
        return repos

    def run(self) -> None:
        for order in self.repos.orders.list_all():
            self.kitchen_controller.ingest_order(order.order_id)

        with ui.tabs().classes("w-full") as tabs:
            kds_tab = ui.tab("UC #8: Kitchen KDS")
            shipper_tab = ui.tab("UC #10: Shipper & COD")
        with ui.tab_panels(tabs, value=kds_tab).classes("w-full"):
            with ui.tab_panel(kds_tab):
                KitchenDisplayView(
                    self.kitchen_controller,
                    hub_id="HUB-001",
                    on_order_ready=self.delivery_controller.create_dispatch_offer,
                ).build()
            with ui.tab_panel(shipper_tab):
                ShipperDeliveryView(self.delivery_controller, shipper_id="SHP-001").build()

        ui.run(title="SaigonBite Fulfillment Demo (524H0023)", port=8091, host='127.0.0.1', reload=False)


if __name__ == "__main__":
    FulfillmentApp().run()
