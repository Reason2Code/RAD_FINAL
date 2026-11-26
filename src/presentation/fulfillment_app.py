"""Runnable NiceGUI fulfillment demo wiring UC #3 -> UC #8 -> UC #10 (author: 524H0023)."""
from __future__ import annotations

from decimal import Decimal

from nicegui import ui

from ..controllers.delivery_controller import ShipperDeliveryController
from ..controllers.kitchen_controller import KitchenOrderController
from ..data_access.repositories.customer_repository import InMemoryCustomerRepository
from ..data_access.repositories.hub_repository import InMemoryHubRepository
from ..data_access.repositories.menu_repository import InMemoryMenuRepository
from ..data_access.repositories.order_repository import InMemoryOrderRepository
from ..data_access.repositories.repository_bundle import RepositoryBundle
from ..data_access.repositories.voucher_repository import InMemoryVoucherRepository
from ..domain.entities.cart_item import CartItem
from ..domain.entities.customer_address import CustomerAddress
from ..domain.entities.customer_enums import AddressType
from ..domain.entities.hub import Hub
from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod, PaymentState
from ..domain.entities.payment_transaction import PaymentTransaction
from ..domain.entities.shipper import Shipper
from ..domain.services.cash_ledger_service import CashLedgerService
from ..domain.services.delivery_service import DeliveryDispatchService
from ..domain.services.kitchen_service import KitchenFulfillmentService
from .delivery_view import ShipperDeliveryView
from .kitchen_view import KitchenDisplayView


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

        ui.run(title="SaigonBite Fulfillment Demo (524H0023)", reload=False)


if __name__ == "__main__":
    FulfillmentApp().run()
