"""Runnable NiceGUI Platform Management demo wiring UC #14 & UC #16 (author: 524H0006)."""
from __future__ import annotations

from decimal import Decimal

from nicegui import ui

from ..controllers.management_report_controller import ManagementReportController
from ..controllers.menu_catalog_controller import MenuCatalogController
from ..data_access.repositories.customer_repository import InMemoryCustomerRepository
from ..data_access.repositories.hub_repository import InMemoryHubRepository
from ..data_access.repositories.menu_repository import InMemoryMenuRepository
from ..data_access.repositories.order_repository import InMemoryOrderRepository
from ..data_access.repositories.reporting_repository import InMemoryReportingRepository
from ..data_access.repositories.repository_bundle import RepositoryBundle
from ..data_access.repositories.voucher_repository import InMemoryVoucherRepository
from ..domain.entities.cart_item import CartItem
from ..domain.entities.catalog_enums import MenuItemState, StationType
from ..domain.entities.customer_address import CustomerAddress
from ..domain.entities.customer_enums import AddressType
from ..domain.entities.hub import Hub
from ..domain.entities.menu_item import MenuItem
from ..domain.entities.order_aggregate import Order
from ..domain.entities.order_enums import PaymentMethod, PaymentState
from ..domain.entities.payment_transaction import PaymentTransaction
from ..domain.entities.virtual_brand import VirtualBrand
from ..domain.services.catalog_service import CatalogService
from ..domain.services.report_analytics_service import ReportAnalyticsService
from .brand_detail_view import BrandDetailView
from .catalog_management_view import CatalogManagementView
from .reporting_dashboard_view import ReportingDashboardView


class PlatformManagementApp:
    """Composes seeded repositories, controllers, and NiceGUI views for UC #14 & UC #16 demo."""

    def __init__(self) -> None:
        self.repos = self._seed_repositories()
        self.reporting_repo = InMemoryReportingRepository(
            order_repository=self.repos.orders,
            hub_repository=self.repos.hubs,
            brand_repository=self.repos.brands,
        )
        self.catalog_service = CatalogService(
            brand_repository=self.repos.brands,
            menu_item_repository=self.repos.items,
            hub_repository=self.repos.hubs,
            legacy_menu_repository=self.repos.menu_items,
        )
        self.report_service = ReportAnalyticsService(self.reporting_repo)
        self.catalog_controller = MenuCatalogController(self.catalog_service)
        self.report_controller = ManagementReportController(self.report_service)

        # Seed one historical locked daily-cutoff audit snapshot for the ledger table
        self.report_service.run_daily_cutoff_audit(
            hub_id="HUB-001",
            remitted_cash_amount=Decimal("222500"),
        )

    def _seed_repositories(self) -> RepositoryBundle:
        repos = RepositoryBundle(
            customers=InMemoryCustomerRepository(),
            hubs=InMemoryHubRepository(),
            menu_items=InMemoryMenuRepository(),
            orders=InMemoryOrderRepository(),
            vouchers=InMemoryVoucherRepository(),
        )

        # Seed Hubs (including one at 90% BUSY threshold to showcase capacity monitor)
        repos.hubs.save(Hub("HUB-001", "D1 Central Hub", "District 1", 10.7769, 106.7009, 30, 27))
        repos.hubs.save(Hub("HUB-002", "Binh Thanh Hub", "Binh Thanh", 10.8012, 106.7109, 25, 11))
        repos.hubs.save(Hub("HUB-003", "Thu Duc Node", "Thu Duc", 10.8491, 106.7537, 20, 4))
        repos.hubs.save(Hub("HUB-004", "D7 South Hub", "District 7", 10.7340, 106.7218, 25, 12))

        # Seed Virtual Brands (matching SQL seed IDs & Stitch design concepts)
        brands = [
            VirtualBrand(
                brand_id="BR-001",
                brand_name="Phở Chợ Lớn",
                assigned_hub_id="HUB-001",
                cuisine_type="Traditional Vietnamese Pho",
                brand_description="Broth-focused / Slow-simmered noodle bowls",
            ),
            VirtualBrand(
                brand_id="BR-002",
                brand_name="Bánh Mì Giòn Saigon",
                assigned_hub_id="HUB-001",
                cuisine_type="Street Food & Sandwiches",
                brand_description="High turnaround bake with charcoal-grilled pork",
            ),
            VirtualBrand(
                brand_id="BR-003",
                brand_name="Cơm Tấm Đêm Sài Gòn",
                assigned_hub_id="HUB-002",
                cuisine_type="Broken Rice Specialties",
                brand_description="BBQ pork chop, steamed egg meatloaf",
            ),
            VirtualBrand(
                brand_id="BR-004",
                brand_name="Trà Sữa Bếp Mẹ",
                assigned_hub_id="HUB-004",
                cuisine_type="Beverages & Desserts",
                brand_description="Milk tea, house toppings, caramel flan",
            ),
        ]
        brands[3].deactivate()
        for brand in brands:
            repos.brands.save(brand)

        # Seed Menu Items (including one 86-ed OUT_OF_STOCK item)
        items = [
            MenuItem(
                item_id="MI-001",
                brand_id="BR-001",
                item_name="Phở Bò Đặc Biệt",
                item_description="Special beef noodle soup with brisket, rare steak, and tendon",
                station_type=StationType.BROTH,
                item_base_price=Decimal("75000"),
            ),
            MenuItem(
                item_id="MI-002",
                brand_id="BR-002",
                item_name="Bánh Mì Thịt Nướng",
                item_description="Crispy baguette with lemongrass charcoal-grilled pork",
                station_type=StationType.GRILL,
                item_base_price=Decimal("45000"),
            ),
            MenuItem(
                item_id="MI-003",
                brand_id="BR-001",
                item_name="Phở Gà Ta",
                item_description="Free-range chicken pho with ginger fish sauce",
                station_type=StationType.BROTH,
                item_base_price=Decimal("68000"),
                is_available=False,
                item_state=MenuItemState.OUT_OF_STOCK,
            ),
            MenuItem(
                item_id="MI-004",
                brand_id="BR-003",
                item_name="Cơm Tấm Sườn Bì Chả",
                item_description="Broken rice with grilled pork chop, shredded skin, and egg meatloaf",
                station_type=StationType.ASSEMBLY,
                item_base_price=Decimal("65000"),
            ),
        ]
        for item in items:
            repos.items.save(item)
            parent = repos.brands.find_by_id(item.brand_id)
            if parent is not None:
                repos.menu_items.item_to_hub[item.item_id] = parent.assigned_hub_id

        # Seed Orders & Payments so UC #16 Sales and COD Audit tabs display live metrics
        order1 = Order(
            customer_id="CUST-001",
            hub_id="HUB-001",
            address=CustomerAddress("123 Le Loi", "District 1", AddressType.HOME),
            distance_km=Decimal("2.5"),
        )
        order1.add_item(CartItem("MI-001", "BR-001", "Phở Bò Đặc Biệt", Decimal("75000"), 2))
        order1.add_item(CartItem("MI-002", "BR-002", "Bánh Mì Thịt Nướng", Decimal("45000"), 1))
        order1.delivery_fee = Decimal("27500")
        order1.attach_payment(
            PaymentTransaction(
                order_id=order1.order_id,
                method=PaymentMethod.COD,
                amount=order1.grand_total(),
                state=PaymentState.COD_PENDING,
            )
        )
        order1.mark_placed()
        order1.payment.state = PaymentState.COD_COLLECTED
        repos.orders.save(order1)

        order2 = Order(
            customer_id="CUST-002",
            hub_id="HUB-002",
            address=CustomerAddress("88 Dien Bien Phu", "Binh Thanh", AddressType.OFFICE),
            distance_km=Decimal("3.0"),
        )
        order2.add_item(CartItem("MI-004", "BR-003", "Cơm Tấm Sườn Bì Chả", Decimal("65000"), 3))
        order2.delivery_fee = Decimal("25000")
        order2.attach_payment(
            PaymentTransaction(
                order_id=order2.order_id,
                method=PaymentMethod.COD,
                amount=order2.grand_total(),
                state=PaymentState.COD_PENDING,
            )
        )
        order2.mark_placed()
        repos.orders.save(order2)

        return repos

    def _show_brand_list(self, container: ui.element) -> None:
        container.clear()
        with container:
            CatalogManagementView(
                self.catalog_controller,
                on_open_brand=lambda bid: self._show_brand_detail(container, bid),
            ).build()

    def _show_brand_detail(self, container: ui.element, brand_id: str) -> None:
        container.clear()
        with container:
            BrandDetailView(
                self.catalog_controller,
                brand_id=brand_id,
                on_back=lambda: self._show_brand_list(container),
            ).build()

    def run(self) -> None:
        with ui.tabs().classes("w-full bg-white border-b border-slate-200 px-4") as tabs:
            catalog_tab = ui.tab("UC #14: Virtual Brand & Menu Catalog", icon="storefront")
            reports_tab = ui.tab("UC #16: Management & Financial Reports", icon="analytics")

        with ui.tab_panels(tabs, value=catalog_tab).classes("w-full bg-slate-50 min-h-screen"):
            with ui.tab_panel(catalog_tab):
                catalog_slot = ui.column().classes("w-full")
                self._show_brand_list(catalog_slot)
            with ui.tab_panel(reports_tab):
                ReportingDashboardView(self.report_controller).build()

        ui.run(title="SaigonBite Platform Management Demo (524H0006)", reload=False)


if __name__ == "__main__":
    PlatformManagementApp().run()
