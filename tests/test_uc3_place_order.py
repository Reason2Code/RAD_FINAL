"""Tests for UC #3: Place an Order (author: 524H0003)."""
from __future__ import annotations

from decimal import Decimal

import pytest

from src.controllers.cart_item_dto import CartItemDTO
from src.controllers.order_controller import OrderPlacementController
from src.domain.entities.cart_item import CartItem
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.hub import Hub
from src.domain.entities.local_customer import LocalCustomer
from src.domain.entities.order_aggregate import Order
from src.domain.entities.order_enums import OrderState, PaymentMethod, PaymentState
from src.domain.entities.voucher import Voucher
from src.domain.services.order_service import OrderPlacementService
from src.domain.services.pricing_engine import PricingEngine
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
from src.data_access.repositories.repository_bundle import RepositoryBundle
from src.data_access.repositories.voucher_repository import InMemoryVoucherRepository


class DemoMaps:
    def calculate_distance_km(self, lat1, lon1, lat2, lon2):
        return 4.5


class DemoPaymentGateway:
    def authorize(self, method, amount, token):
        return {"success": True, "reference": "TXN-DEMO-123"}


@pytest.fixture
def repos():
    customer_repo = InMemoryCustomerRepository()
    hub_repo = InMemoryHubRepository()
    menu_repo = InMemoryMenuRepository()
    order_repo = InMemoryOrderRepository()
    voucher_repo = InMemoryVoucherRepository()

    # Seed hub
    hub = Hub(
        hub_id="HUB-001",
        name="District 1 Hub",
        district="District 1",
        latitude=10.7769,
        longitude=106.7009,
        capacity=30,
    )
    hub_repo.save(hub)

    # Seed menu items
    menu_repo.item_to_hub = {
        "MI-001": "HUB-001",
        "MI-002": "HUB-001",
    }

    # Seed voucher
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


@pytest.fixture
def service(repos):
    return OrderPlacementService(
        pricing_engine=PricingEngine(),
        maps_adapter=DemoMaps(),
        payment_gateway=DemoPaymentGateway(),
        repositories=repos,
    )


@pytest.fixture
def controller(service):
    return OrderPlacementController(service)


@pytest.fixture
def customer(repos):
    customer = LocalCustomer(
        full_name="Test User",
        password_hash="hash",
        phone_number="0901234567",
        customer_id="CUST-001",
    )
    repos.customers.save_account(customer)
    return customer


@pytest.fixture
def address(customer, repos):
    addr = CustomerAddress(
        street="123 Le Loi",
        district="District 1",
        latitude=10.7769,
        longitude=106.7009,
        address_id="ADDR-001",
    )
    customer.add_address(addr)
    repos.customers.save_address(customer, addr)
    return addr


def test_prepare_checkout_calculates_totals(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
        CartItemDTO(
            menu_item_id="MI-002",
            brand_id="BR-001",
            name="Bánh Mì Thịt",
            unit_price=Decimal("45000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    assert result.order.food_subtotal == Decimal("175000")
    assert result.order.delivery_fee == Decimal("37500")
    assert result.order.grand_total() == Decimal("212500")
    assert result.order.distance_km == Decimal("4.5")
    assert result.order.state == OrderState.PRICED


def test_apply_voucher_reduces_total(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    discount = controller.apply_voucher(result.order, "SAIGON20")
    assert discount == Decimal("26000")  # 20% of 130000
    assert result.order.grand_total() == Decimal("141500")  # 130000 + 37500 - 26000
    assert result.order.voucher_code == "SAIGON20"


def test_submit_order_with_cod(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    order = controller.submit_order(result.order, PaymentMethod.COD, None)
    assert order.state == OrderState.PLACED
    assert order.payment.state == PaymentState.COD_PENDING
    assert order.address.address_id == address.address_id


def test_submit_order_with_gateway(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    order = controller.submit_order(result.order, PaymentMethod.DOMESTIC_GATEWAY, "token123")
    assert order.state == OrderState.PLACED
    assert order.payment.state == PaymentState.AUTHORIZED
    assert order.payment.gateway_reference == "TXN-DEMO-123"


def test_hub_capacity_reservation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    hub = controller.service.repos.hubs.find_by_id("HUB-001")
    assert hub.active_orders == 0
    controller.submit_order(result.order, PaymentMethod.COD, None)
    hub = controller.service.repos.hubs.find_by_id("HUB-001")
    assert hub.active_orders == 1


def test_invalid_voucher_rejected(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    with pytest.raises(ValueError, match="Voucher not found"):
        controller.apply_voucher(result.order, "INVALID")


def test_empty_cart_rejected(controller, customer, address):
    with pytest.raises(ValueError, match="Cart is empty"):
        controller.prepare_checkout(customer, address.address_id, [])


def test_mixed_hub_items_rejected(controller, customer, address):
    # Add a second hub and menu item for testing
    hub2 = Hub(
        hub_id="HUB-002",
        name="District 2 Hub",
        district="District 2",
        latitude=10.7626,
        longitude=106.6602,
        capacity=30,
    )
    controller.service.repos.hubs.save(hub2)
    controller.service.repos.menu_items.item_to_hub["MI-999"] = "HUB-002"

    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
        CartItemDTO(
            menu_item_id="MI-999",
            brand_id="BR-999",
            name="Foreign Item",
            unit_price=Decimal("50000"),
            quantity=1,
        ),
    ]
    with pytest.raises(ValueError, match="same hub"):
        controller.prepare_checkout(customer, address.address_id, cart)


def test_busy_hub_rejected(controller, customer, address):
    hub = controller.service.repos.hubs.find_by_id("HUB-001")
    hub.active_orders = 27  # 90% of 30
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    with pytest.raises(ValueError, match="Hub is BUSY"):
        controller.prepare_checkout(customer, address.address_id, cart)


def test_payment_method_validation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    with pytest.raises(ValueError, match="Payment method is not eligible"):
        controller.submit_order(result.order, PaymentMethod.INTERNATIONAL_GATEWAY, "token")


def test_order_cancellation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    order = controller.submit_order(result.order, PaymentMethod.COD, None)
    assert order.state == OrderState.PLACED
    order.cancel()
    assert order.state == OrderState.CANCELLED


def test_voucher_min_spend_validation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("40000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    with pytest.raises(ValueError, match="Voucher is invalid"):
        controller.apply_voucher(result.order, "SAIGON20")


def test_voucher_brand_restriction(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-002",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    with pytest.raises(ValueError, match="Voucher is invalid"):
        controller.apply_voucher(result.order, "SAIGON20")


def test_payment_failure_preserves_order(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    # Create a failing payment gateway
    class FailingGateway:
        def authorize(self, method, amount, token):
            return {"success": False, "reference": None}
    
    controller.service.payment_gateway = FailingGateway()
    with pytest.raises(ValueError, match="Payment declined"):
        controller.submit_order(result.order, PaymentMethod.DOMESTIC_GATEWAY, "invalid-token")
    saved = controller.service.repos.orders.find_by_id(result.order.order_id)
    assert saved is not None
    assert saved.state == OrderState.AWAITING_PAYMENT


def test_delivery_address_not_found(controller, customer):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    with pytest.raises(ValueError, match="Delivery address not found"):
        controller.prepare_checkout(customer, "INVALID-ADDR", cart)


def test_hotel_address_cod_restriction(controller, customer):
    from src.domain.entities.customer_enums import AddressType
    hotel_addr = CustomerAddress(
        street="Hotel",
        district="District 1",
        location_type=AddressType.HOTEL,
        address_id="HOTEL-001",
    )
    customer.add_address(hotel_addr)
    controller.service.repos.customers.save_address(customer, hotel_addr)

    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, hotel_addr.address_id, cart)
    assert PaymentMethod.COD not in result.payment_methods


def test_cod_limit_enforcement(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("260000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    # 2 * 260000 = 520000 + 37500 delivery = 557500 > 500000 COD limit
    assert result.order.grand_total() > Decimal("500000")
    assert PaymentMethod.COD not in result.payment_methods


def test_order_brand_ids(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
        CartItemDTO(
            menu_item_id="MI-002",
            brand_id="BR-002",
            name="Bánh Mì Thịt",
            unit_price=Decimal("45000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    assert result.order.brand_ids() == {"BR-001", "BR-002"}


def test_order_item_line_total(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    assert result.order.items[0].line_total() == Decimal("130000")


def test_voucher_discount_calculation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    voucher = controller.service.repos.vouchers.find_by_code("SAIGON20")
    assert voucher.discount_for(result.order.food_subtotal) == Decimal("26000")  # 20% of 130000


def test_hub_utilization_calculation(controller):
    hub = controller.service.repos.hubs.find_by_id("HUB-001")
    hub.active_orders = 27
    assert hub.utilization() == Decimal("0.9")
    assert hub.is_busy() is True


def test_payment_transaction_creation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    order = controller.submit_order(result.order, PaymentMethod.COD, None)
    assert order.payment is not None
    assert order.payment.amount == Decimal("102500")
    assert order.payment.method == PaymentMethod.COD


def test_order_grand_total_calculation(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=2,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    # 2 * 65000 = 130000 + 37500 delivery = 167500
    assert result.order.grand_total() == Decimal("167500")


def test_order_state_transitions(controller, customer, address):
    cart = [
        CartItemDTO(
            menu_item_id="MI-001",
            brand_id="BR-001",
            name="Phở Bò",
            unit_price=Decimal("65000"),
            quantity=1,
        ),
    ]
    result = controller.prepare_checkout(customer, address.address_id, cart)
    assert result.order.state == OrderState.PRICED
    order = controller.submit_order(result.order, PaymentMethod.COD, None)
    assert order.state == OrderState.PLACED
    order.cancel()
    assert order.state == OrderState.CANCELLED