"""Main NiceGUI application for SaigonBite with new component architecture."""
from __future__ import annotations

from nicegui import ui, app

from src.presentation.components.layout import Layout
from src.presentation.pages.home_page import HomePage
from src.presentation.pages.registration_page import RegistrationPage
from src.presentation.pages.checkout_page import CheckoutPage

from src.controllers.customer_controller import CustomerAccountController
from src.controllers.order_controller import OrderPlacementController
from src.domain.entities.hub import Hub
from src.domain.entities.voucher import Voucher
from src.domain.services.customer_service import CustomerService
from src.domain.services.order_service import OrderPlacementService
from src.domain.services.pricing_engine import PricingEngine
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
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

    return RepositoryBundle(
        customers=customer_repo,
        hubs=hub_repo,
        menu_items=menu_repo,
        orders=order_repo,
        vouchers=voucher_repo,
    )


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
customer_ctrl = CustomerAccountController(customer_service)
order_ctrl = OrderPlacementController(order_service)

# Global state
current_customer = None


def create_layout() -> Layout:
    """Create a new layout instance for each page."""
    layout = Layout('SaigonBite')
    layout.add_nav_item('Home', '/', lambda: ui.navigate.to('/'))
    layout.add_nav_item('Register', '/register', lambda: ui.navigate.to('/register'))
    layout.add_nav_item('Checkout', '/checkout', lambda: ui.navigate.to('/checkout'))
    return layout


def on_registration_complete(customer) -> None:
    """Callback when registration is complete."""
    global current_customer, checkout_page_instance
    current_customer = customer
    checkout_page_instance = CheckoutPage(create_layout(), order_ctrl, customer)
    ui.navigate.to('/checkout')


def on_logout() -> None:
    """Handle logout."""
    global current_customer, checkout_page_instance
    current_customer = None
    checkout_page_instance = None
    ui.navigate.to('/')


# Page routes - each builds its own layout
@ui.page('/')
def main_page():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    home_page = HomePage(layout)
    home_page.show()


@ui.page('/register')
def register_page():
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
        ui.navigate.to('/register')
        return

    layout = create_layout()
    layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()

    # Create new checkout page instance each time (don't cache - layout changes)
    checkout_page = CheckoutPage(layout, order_ctrl, current_customer)
    checkout_page.show()
@ui.page('/menu')
def menu_page():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    with layout.content_container:
        with ui.column().classes('w-full max-w-4xl mx-auto gap-6'):
            ui.label('Menu').classes('text-h4 text-center mb-4')
            ui.label('Menu page coming soon...').classes('text-center text-gray-500')


@ui.page('/addresses')
def addresses_page():
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    with layout.content_container:
        with ui.column().classes('w-full max-w-4xl mx-auto gap-6'):
            ui.label('My Addresses').classes('text-h4 text-center mb-4')
            ui.label('Address management coming soon...').classes('text-center text-gray-500')


@ui.page('/track/{order_id}')
def track_page(order_id: str):
    layout = create_layout()
    if current_customer:
        layout.set_user_info({'name': current_customer.full_name, 'id': current_customer.customer_id})
    layout.build()
    with layout.content_container:
        with ui.column().classes('w-full max-w-4xl mx-auto gap-6'):
            ui.label(f'Track Order: {order_id}').classes('text-h4 text-center mb-4')
            ui.label('Order tracking coming soon...').classes('text-center text-gray-500')


if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title='SaigonBite', port=8080, host='0.0.0.0', show=False)