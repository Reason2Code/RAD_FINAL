"""Main NiceGUI application for SaigonBite with unified 6-UC routes (authors: 524H0003, 524H0023, 524H0006)."""
from __future__ import annotations

from nicegui import ui, app

from src.presentation.components.layout import Layout
from src.presentation.pages.home_page import HomePage
from src.presentation.pages.login_page import LoginPage
from src.presentation.pages.registration_page import RegistrationPage
from src.presentation.pages.checkout_page import CheckoutPage
from src.presentation.pages.kitchen_page import KitchenPage
from src.presentation.pages.shipper_page import ShipperPage
from src.presentation.pages.catalog_page import CatalogPage
from src.presentation.pages.brand_detail_page import BrandDetailPage
from src.presentation.pages.reporting_page import ReportingPage

from src.controllers.address_dto import AddressDTO
from src.controllers.cart_item_dto import CartItemDTO
from src.controllers.customer_controller import CustomerAccountController
from src.controllers.order_controller import OrderPlacementController
from src.controllers.kitchen_controller import KitchenOrderController
from src.controllers.delivery_controller import ShipperDeliveryController
from src.controllers.menu_catalog_controller import MenuCatalogController
from src.controllers.management_report_controller import ManagementReportController
from src.domain.entities.catalog_enums import MenuItemState, StationType
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AccountState, AddressType
from src.domain.entities.hub import Hub
from src.domain.entities.local_customer import LocalCustomer
from src.domain.entities.menu_item import MenuItem
from src.domain.entities.order_enums import OrderState
from src.domain.entities.shipper import Shipper
from src.domain.entities.virtual_brand import VirtualBrand
from src.domain.entities.voucher import Voucher
from src.domain.services.customer_service import CustomerService
from src.domain.services.order_service import OrderPlacementService
from src.domain.services.pricing_engine import PricingEngine
from src.domain.services.kitchen_service import KitchenFulfillmentService
from src.domain.services.cash_ledger_service import CashLedgerService
from src.domain.services.delivery_service import DeliveryDispatchService
from src.domain.services.catalog_service import CatalogService
from src.domain.services.report_analytics_service import ReportAnalyticsService
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
from src.data_access.repositories.reporting_repository import InMemoryReportingRepository
from src.data_access.repositories.repository_bundle import RepositoryBundle
from src.data_access.repositories.voucher_repository import InMemoryVoucherRepository
from decimal import Decimal


# Demo adapters
class DemoMaps:
    def calculate_distance_km(self, lat1, lon1, lat2, lon2):
        return 4.5


class DemoPaymentGateway:
    def authorize(self, method, amount, token):
        return {"success": True, "reference": "TXN-DEMO-123"}


class DemoOTP:
    def send_otp(self, contact, channel):
        print(f"[DEMO] OTP sent to {contact} via {channel}: 123456")
        return "123456"

    def validate_otp(self, contact, code, expected):
        return code == expected


def seed_data() -> RepositoryBundle:
    """Seed initial data."""
    customer_repo = InMemoryCustomerRepository()
    hub_repo = InMemoryHubRepository()
    menu_repo = InMemoryMenuRepository()
    order_repo = InMemoryOrderRepository()
    voucher_repo = InMemoryVoucherRepository()

    # Hub
    hub = Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, capacity=30)
    hub_repo.save(hub)

    # Menu items mapping
    menu_repo.item_to_hub = {
        "MI-001": "HUB-001",
        "MI-002": "HUB-001",
    }

    # Voucher
    voucher = Voucher(
        code="SAIGON20",
        discount_type="PERCENTAGE",
        discount_value=Decimal("20"),
        applicable_brand_ids={"BR-001"},
        min_spend=Decimal("100000"),
        max_usage=100,
    )
    voucher_repo.save(voucher)

    bundle = RepositoryBundle(
        customers=customer_repo,
        hubs=hub_repo,
        menu_items=menu_repo,
        orders=order_repo,
        vouchers=voucher_repo,
    )
    # Seed a ready-to-use demo customer for quick login & checkout demo
    demo_customer = LocalCustomer(
        customer_id="CUST-DEMO-01",
        full_name="Nguyen Van A",
        phone_number="0901234567",
        password_hash="demo123",
        account_state=AccountState.ACTIVE,
    )
    demo_addr = CustomerAddress(
        street="123 Le Loi",
        district="District 1",
        location_type=AddressType.HOME,
        is_default=True,
        delivery_note="Call at guard gate",
    )
    demo_customer.add_address(demo_addr)
    bundle.customers.save_address(demo_customer, demo_addr)

    bundle.deliveries.save_shipper(
        Shipper("SHP-001", "Le Minh Tuan", "0909888777", "59X3-123.45", 10.7780, 106.7015)
    )
    bundle.hubs.save(Hub("HUB-002", "District 7 South Hub", "District 7", 10.7340, 106.7218, capacity=25))
    bundle.brands.save(
        VirtualBrand(
            brand_id="BR-001",
            brand_name="Phở Chợ Lớn",
            assigned_hub_id="HUB-001",
            cuisine_type="Traditional Vietnamese Pho",
            brand_description="Broth-focused / Slow-simmered noodle bowls",
        )
    )
    bundle.brands.save(
        VirtualBrand(
            brand_id="BR-002",
            brand_name="Bánh Mì Giòn Saigon",
            assigned_hub_id="HUB-001",
            cuisine_type="Street Food & Sandwiches",
            brand_description="Charcoal-grilled pork and classic Saigon banh mi",
        )
    )
    bundle.items.save(
        MenuItem(
            item_id="MI-001",
            brand_id="BR-001",
            item_name="Phở Bò Đặc Biệt",
            item_description="Special beef noodle soup with brisket and rare steak",
            station_type=StationType.BROTH,
            item_base_price=Decimal("75000"),
        )
    )
    bundle.items.save(
        MenuItem(
            item_id="MI-002",
            brand_id="BR-002",
            item_name="Bánh Mì Thịt Nướng",
            item_description="Crispy baguette with lemongrass charcoal-grilled pork",
            station_type=StationType.GRILL,
            item_base_price=Decimal("45000"),
        )
    )
    bundle.items.save(
        MenuItem(
            item_id="MI-003",
            brand_id="BR-001",
            item_name="Phở Gà Ta",
            item_description="Free-range chicken pho with ginger fish sauce",
            station_type=StationType.BROTH,
            item_base_price=Decimal("68000"),
            is_available=False,
            item_state=MenuItemState.OUT_OF_STOCK,
        )
    )
    return bundle


# Initialize services
repos = seed_data()
customer_service = CustomerService(
    customer_repository=repos.customers,
    otp_adapter=DemoOTP(),
)
pricing = PricingEngine()
order_service = OrderPlacementService(
    pricing_engine=pricing,
    maps_adapter=DemoMaps(),
    payment_gateway=DemoPaymentGateway(),
    repositories=repos,
)
kitchen_service = KitchenFulfillmentService(repos)
cash_ledger_service = CashLedgerService(repos)
delivery_service = DeliveryDispatchService(repos, cash_ledger_service)
reporting_repo = InMemoryReportingRepository(
    order_repository=repos.orders,
    hub_repository=repos.hubs,
    brand_repository=repos.brands,
)
catalog_service = CatalogService(
    brand_repository=repos.brands,
    menu_item_repository=repos.items,
    hub_repository=repos.hubs,
    legacy_menu_repository=repos.menu_items,
)
report_service = ReportAnalyticsService(reporting_repo)

customer_ctrl = CustomerAccountController(customer_service)
order_ctrl = OrderPlacementController(order_service)
kitchen_ctrl = KitchenOrderController(kitchen_service)
delivery_ctrl = ShipperDeliveryController(delivery_service, cash_ledger_service)
catalog_ctrl = MenuCatalogController(catalog_service)
report_ctrl = ManagementReportController(report_service)

# Global state
current_customer = None
cart: dict[str, CartItemDTO] = {}  # menu_item_id -> CartItemDTO built on /menu


def create_layout() -> Layout:
    """Create a new layout instance for each page."""
    layout = Layout('SaigonBite', on_logout=on_logout)
    layout.add_nav_item('Home', '/', lambda: ui.navigate.to('/'))
    layout.add_nav_item('Menu', '/menu', lambda: ui.navigate.to('/menu'))
    layout.add_nav_item('Checkout', '/checkout', lambda: ui.navigate.to('/checkout'))
    layout.add_nav_item('Addresses', '/addresses', lambda: ui.navigate.to('/addresses'))
    layout.add_nav_item('Kitchen KDS', '/kitchen', lambda: ui.navigate.to('/kitchen'))
    layout.add_nav_item('Shipper', '/shipper', lambda: ui.navigate.to('/shipper'))
    layout.add_nav_item('Catalog', '/catalog', lambda: ui.navigate.to('/catalog'))
    layout.add_nav_item('Reports', '/reports', lambda: ui.navigate.to('/reports'))
    return layout


def on_registration_complete(customer) -> None:
    """Callback when registration or login is complete."""
    global current_customer
    current_customer = customer
    ui.navigate.to('/checkout')


def on_logout() -> None:
    """Handle logout."""
    global current_customer
    current_customer = None
    ui.navigate.to('/')


# Page routes - each builds its own layout
@ui.page('/')
def main_page():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    home_page = HomePage(layout, is_signed_in=lambda: current_customer is not None)
    home_page.show()


@ui.page('/login')
def login_page_route():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    LoginPage(layout, customer_ctrl, on_login=on_registration_complete).show()


@ui.page('/register')
def register_page():
    if current_customer is not None:
        ui.navigate.to('/checkout')
        return
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    registration_page = RegistrationPage(layout, customer_ctrl, on_complete=on_registration_complete)
    registration_page.show()


@ui.page('/checkout')
def checkout_page_route():
    global current_customer
    if current_customer is None:
        ui.navigate.to('/login')
        return

    if not cart:
        ui.navigate.to('/menu')
        return

    layout = create_layout()
    layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()

    checkout_page = CheckoutPage(layout, order_ctrl, current_customer, cart_items=list(cart.values()))
    checkout_page.show()


@ui.page('/menu')
def menu_page():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    brands = catalog_ctrl.list_brands(include_archived=False)

    def _qty(item_id: str) -> int:
        return cart[item_id].quantity if item_id in cart else 0

    def _summary_text() -> str:
        count = sum(c.quantity for c in cart.values())
        total = sum(c.unit_price * c.quantity for c in cart.values())
        return f'{count} item(s) in cart - {total:,.0f} VND'

    with layout.content_container:
        with ui.column().classes('w-full max-w-4xl mx-auto gap-6'):
            ui.label('SaigonBite Live Menu').classes('text-h4 text-center mb-2')
            summary = ui.label(_summary_text()).classes('text-subtitle1 text-primary self-center')
            checkout_btn = ui.button(
                'Proceed to Checkout', on_click=lambda: ui.navigate.to('/checkout')
            ).classes('bg-primary text-white self-center')
            checkout_btn.set_enabled(bool(cart))

            def _change(item, delta: int, qty_label) -> None:
                new_qty = max(0, _qty(item.item_id) + delta)
                if new_qty == 0:
                    cart.pop(item.item_id, None)
                else:
                    cart[item.item_id] = CartItemDTO(
                        item.item_id, item.brand_id, item.item_name, float(item.item_base_price), new_qty
                    )
                qty_label.set_text(str(new_qty))
                summary.set_text(_summary_text())
                checkout_btn.set_enabled(bool(cart))

            for brand in brands:
                items = catalog_ctrl.list_menu_items(brand.brand_id, include_archived=False)
                with ui.card().classes('w-full p-4 gap-2'):
                    ui.label(f'{brand.brand_name} ({brand.assigned_hub_id})').classes('text-h6 font-bold')
                    ui.label(brand.brand_description).classes('text-sm text-gray-600')
                    for item in items:
                        status_txt = 'In Stock' if item.is_available else 'Out of Stock'
                        status_cls = 'text-green-700' if item.is_available else 'text-red-600'
                        with ui.row().classes('w-full items-center justify-between border-t pt-2'):
                            ui.label(f'{item.item_name} \u2014 {item.item_base_price:,.0f} VND')
                            with ui.row().classes('items-center gap-2'):
                                ui.label(status_txt).classes(f'text-sm font-medium {status_cls}')
                                qty_label = ui.label(str(_qty(item.item_id))).classes('w-6 text-center')
                                minus = ui.button(icon='remove', on_click=lambda i=item, q=qty_label: _change(i, -1, q))
                                plus = ui.button(icon='add', on_click=lambda i=item, q=qty_label: _change(i, 1, q))
                                minus.props('flat round dense')
                                plus.props('flat round dense')
                                if not item.is_available:
                                    minus.set_enabled(False)
                                    plus.set_enabled(False)


@ui.page('/profile')
def profile_page():
    if current_customer is None:
        ui.navigate.to('/login')
        return
    layout = create_layout()
    layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    active_addresses = customer_ctrl.list_addresses(current_customer.customer_id)
    with layout.content_container:
        with ui.column().classes('w-full max-w-3xl mx-auto gap-4'):
            ui.label('My Profile').classes('text-h4 text-center mb-2')
            with ui.card().classes('w-full p-4 gap-2'):
                rows = [
                    ('Name', current_customer.full_name),
                    ('Contact', current_customer.contact_identifier()),
                    ('Account type', type(current_customer).__name__),
                    ('Status', getattr(current_customer.account_state, 'value', str(current_customer.account_state))),
                    ('Saved addresses', str(len(active_addresses))),
                ]
                for label, value in rows:
                    with ui.row().classes('w-full justify-between border-b pb-1'):
                        ui.label(label).classes('text-gray-600')
                        ui.label(value).classes('font-medium')
            with ui.row().classes('gap-3 self-center'):
                ui.button('Manage Addresses', on_click=lambda: ui.navigate.to('/addresses')).classes('bg-primary text-white')
                ui.button('Logout', on_click=on_logout).props('outline').classes('text-red-600')


@ui.page('/addresses')
def addresses_page():
    if current_customer is None:
        ui.navigate.to('/login')
        return
    layout = create_layout()
    layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    with layout.content_container:
        with ui.column().classes('w-full max-w-3xl mx-auto gap-4'):
            ui.label('My Delivery Addresses').classes('text-h4 text-center mb-2')
            addr_list = ui.column().classes('w-full gap-2')

            def _render() -> None:
                addr_list.clear()
                with addr_list:
                    for addr in customer_ctrl.list_addresses(current_customer.customer_id):
                        with ui.card().classes('w-full p-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label(f'{addr.street}, {addr.district} ({addr.location_type.value})')
                                ui.button(
                                    'Archive',
                                    on_click=lambda aid=addr.address_id: (
                                        customer_ctrl.archive_address(current_customer.customer_id, aid),
                                        _render(),
                                    ),
                                ).props('flat color=negative')

            _render()
            with ui.card().classes('w-full p-4 gap-2'):
                ui.label('Add New Address').classes('text-h6')
                street_in = ui.input('Street Address').classes('w-full')
                district_in = ui.input('District', value='District 1').classes('w-full')
                type_in = ui.select(options=['HOME', 'OFFICE', 'HOTEL'], value='HOME', label='Type').classes('w-full')

                def _add() -> None:
                    try:
                        customer_ctrl.add_address(
                            current_customer.customer_id,
                            AddressDTO(street=street_in.value, district=district_in.value, location_type=AddressType(type_in.value)),
                        )
                        ui.notify('Address added!', type='positive')
                        _render()
                    except ValueError as exc:
                        ui.notify(str(exc), type='negative')

                ui.button('Save Address', on_click=_add).classes('bg-primary text-white')


@ui.page('/kitchen')
def kitchen_page_route():
    # Auto-ingest newly PLACED orders from UC #3 checkout into UC #8 KDS
    for order in repos.orders.list_all():
        if order.state is OrderState.PLACED:
            kitchen_ctrl.ingest_order(order.order_id, capacity_already_reserved=True)
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    KitchenPage(
        layout,
        kitchen_ctrl,
        hub_id='HUB-001',
        on_order_ready=delivery_ctrl.create_dispatch_offer,
    ).show()


@ui.page('/shipper')
def shipper_page_route():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    ShipperPage(layout, delivery_ctrl, shipper_id='SHP-001').show()


@ui.page('/catalog')
def catalog_page_route():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    CatalogPage(layout, catalog_ctrl).show()


@ui.page('/catalog/{brand_id}')
def brand_detail_page_route(brand_id: str):
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    BrandDetailPage(layout, catalog_ctrl, brand_id=brand_id).show()


@ui.page('/reports')
def reports_page_route():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    ReportingPage(layout, report_ctrl).show()


@ui.page('/track/{order_id}')
def track_page(order_id: str):
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    order = repos.orders.find_by_id(order_id)
    kitchen_order = repos.kitchen.find_kitchen_order(order_id)
    assignment = repos.deliveries.find_assignment_by_order(order_id)
    with layout.content_container:
        with ui.column().classes('w-full max-w-3xl mx-auto gap-4'):
            ui.label(f'Track Order: {order_id}').classes('text-h4 text-center mb-2')
            if order is None:
                ui.label('Order not found.').classes('text-center text-red-600')
            else:
                with ui.card().classes('w-full p-4'):
                    ui.label(f'Status: {order.state.value}').classes('text-lg font-bold')
                    ui.label(f'Hub: {order.hub_id} | Grand Total: {order.grand_total():,.0f} VND')
                    if kitchen_order and kitchen_order.rack_slot:
                        ui.label(
                            f'Pickup Rack: {kitchen_order.rack_slot} (QR: {kitchen_order.qr_code})'
                        )
                    if assignment:
                        ui.label(
                            f'Delivery: {assignment.status.value} | Shipper: {assignment.shipper_id or "Unassigned"}'
                        )


if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title='SaigonBite', port=8080, host='0.0.0.0', show=False)