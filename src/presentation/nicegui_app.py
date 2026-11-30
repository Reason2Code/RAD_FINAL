"""NiceGUI web application for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from decimal import Decimal

from nicegui import ui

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
from src.presentation.address_management_view import AddressManagementView
from src.presentation.checkout_view import CheckoutView
from src.presentation.registration_view import RegistrationView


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
    customer_repo = InMemoryCustomerRepository()
    hub_repo = InMemoryHubRepository()
    menu_repo = InMemoryMenuRepository()
    order_repo = InMemoryOrderRepository()
    voucher_repo = InMemoryVoucherRepository()

    # Hub
    hub = Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, capacity=30)
    hub_repo.save(hub)

    # Menu items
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


# Global state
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

# Store customer in session
current_customer = None


def on_customer_verified(customer) -> None:
    """Keep the activated customer in session and open address management."""
    global current_customer
    current_customer = customer
    ui.navigate.to('/addresses')


# Views
reg_view = RegistrationView(customer_ctrl, on_verified=on_customer_verified)
checkout_view = CheckoutView(order_ctrl)
address_view = AddressManagementView(customer_ctrl, on_continue=lambda: ui.navigate.to('/checkout'))


@ui.page('/')
def main_page():
    """Main page - redirect to registration."""
    ui.navigate.to('/register')


@ui.page('/register')
def register_page():
    """Registration page for UC #1."""
    reg_view.build()


@ui.page('/addresses')
def addresses_page():
    """Delivery address management page."""
    if current_customer is None:
        ui.label('Please register first').classes('text-h4 text-center')
        ui.button('Go to Registration', on_click=lambda: ui.navigate.to('/register')).classes('mt-4')
        return

    address_view.build(current_customer)


@ui.page('/checkout')
def checkout_page():
    """Checkout page for UC #3."""
    if current_customer is None:
        ui.label('Please register first').classes('text-h4 text-center')
        ui.button('Go to Registration', on_click=lambda: ui.navigate.to('/register')).classes('mt-4')
        return

    checkout_view.build(current_customer)


if __name__ in {"__main__", "__mp_main__"}:
    ui.run(title='SaigonBite', port=8080, host='0.0.0.0', show=False)
