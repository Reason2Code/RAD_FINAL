"""Shared bootstrap and seed module for SaigonBite unified app.

Contains DemoMaps, DemoPaymentGateway, DemoOTP adapters and a single
unified seed_data() that merges the richer seeds from platform_management_app.py
(4 hubs, 4 brands incl. inactive BR-004, 4 items, 2 orders with COD payments)
with the core seed from app.py.
"""

from __future__ import annotations

from decimal import Decimal

from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
from src.data_access.repositories.repository_bundle import RepositoryBundle
from src.data_access.repositories.voucher_repository import InMemoryVoucherRepository
from src.domain.entities.cart_item import CartItem
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AccountState, AddressType
from src.domain.entities.hub import Hub
from src.domain.entities.local_customer import LocalCustomer
from src.domain.entities.menu_item import MenuItem
from src.domain.entities.order_aggregate import Order
from src.domain.entities.order_enums import OrderState, PaymentMethod, PaymentState
from src.domain.entities.payment_transaction import PaymentTransaction
from src.domain.entities.shipper import Shipper
from src.domain.entities.virtual_brand import VirtualBrand
from src.domain.entities.voucher import Voucher
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository
from src.data_access.repositories.virtual_brand_repository import InMemoryVirtualBrandRepository
from src.data_access.repositories.menu_item_repository import InMemoryMenuItemRepository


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
    """Unified seed data merging core + platform management seeds.

    This single function replaces the duplicated seed_data() in:
    - src/presentation/app.py
    - src/presentation/nicegui_app.py
    - src/presentation/fulfillment_app.py
    - src/presentation/platform_management_app.py
    """
    customer_repo = InMemoryCustomerRepository()
    hub_repo = InMemoryHubRepository()
    menu_repo = InMemoryMenuRepository()
    order_repo = InMemoryOrderRepository()
    voucher_repo = InMemoryVoucherRepository()
    brands_repo = InMemoryVirtualBrandRepository()
    items_repo = InMemoryMenuItemRepository()

    # --- Hubs ---
    hub_repo.save(Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, capacity=30))
    hub_repo.save(Hub("HUB-002", "District 7 South Hub", "District 7", 10.7340, 106.7218, capacity=25))

    # --- Menu items mapping ---
    menu_repo.item_to_hub = {
        "MI-001": "HUB-001",
        "MI-002": "HUB-001",
    }

    # --- Voucher ---
    voucher = Voucher(
        code="SAIGON20",
        discount_type="PERCENTAGE",
        discount_value=Decimal("20"),
        applicable_brand_ids={"BR-001"},
        min_spend=Decimal("100000"),
        max_usage=100,
    )
    voucher_repo.save(voucher)

    # --- Demo customer ---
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
    customer_repo.save_account(demo_customer)
    customer_repo.save_address(demo_customer, demo_addr)

    # --- Seed shippers from platform management ---
    hub_repo.save(Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, capacity=30))
    hub_repo.save(Hub("HUB-002", "District 7 South Hub", "District 7", 10.7340, 106.7218, capacity=25))

    # --- Brands (including inactive BR-004 from platform management) ---
    brands_repo.save(
        VirtualBrand(
            brand_id="BR-001",
            brand_name="Phở Chợ Lớn",
            assigned_hub_id="HUB-001",
            cuisine_type="Traditional Vietnamese Pho",
            brand_description="Broth-focused / Slow-simmered noodle bowls",
        )
    )
    brands_repo.save(
        VirtualBrand(
            brand_id="BR-002",
            brand_name="Bánh Mì Giòn Saigon",
            assigned_hub_id="HUB-001",
            cuisine_type="Street Food & Sandwiches",
            brand_description="Charcoal-grilled pork and classic Saigon banh mi",
        )
    )
    brands_repo.save(
        VirtualBrand(
            brand_id="BR-003",
            brand_name="Cơm Tấm Đêm Sài Gòn",
            assigned_hub_id="HUB-002",
            cuisine_type="Broken Rice Specialties",
            brand_description="BBQ pork chop, steamed egg meatloaf",
        )
    )
    br004 = VirtualBrand(
        brand_id="BR-004",
        brand_name="Trà Sữa Bếp Mẹ",
        assigned_hub_id="HUB-004",
        cuisine_type="Beverages & Desserts",
        brand_description="Milk tea, house toppings, caramel flan",
    )
    br004.deactivate()
    brands_repo.save(br004)

    # --- Menu Items (including OUT_OF_STOCK MI-003) ---
    items_repo.save(
        MenuItem(
            item_id="MI-001",
            brand_id="BR-001",
            item_name="Phở Bò Đặc Biệt",
            item_description="Special beef noodle soup with brisket and rare steak",
            station_type="BROTH",
            item_base_price=Decimal("75000"),
        )
    )
    items_repo.save(
        MenuItem(
            item_id="MI-002",
            brand_id="BR-002",
            item_name="Bánh Mì Thịt Nướng",
            item_description="Crispy baguette with lemongrass charcoal-grilled pork",
            station_type="GRILL",
            item_base_price=Decimal("45000"),
        )
    )
    items_repo.save(
        MenuItem(
            item_id="MI-003",
            brand_id="BR-001",
            item_name="Phở Gà Ta",
            item_description="Free-range chicken pho with ginger fish sauce",
            station_type="BROTH",
            item_base_price=Decimal("68000"),
            is_available=False,
            item_state="OUT_OF_STOCK",
        )
    )
    items_repo.save(
        MenuItem(
            item_id="MI-004",
            brand_id="BR-003",
            item_name="Cơm Tấm Sườn Bì Chả",
            item_description="Broken rice with grilled pork chop, shredded skin, and egg meatloaf",
            station_type="ASSEMBLY",
            item_base_price=Decimal("65000"),
        )
    )

    # --- Orders (2 orders with COD from platform management) ---
    # Order 1: CUST-DEMO-01
    order1 = Order(
        customer_id="CUST-DEMO-01",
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
    order_repo.save(order1)

    # Order 2: Another customer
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
    order_repo.save(order2)

    bundle = RepositoryBundle(
        customers=customer_repo,
        hubs=hub_repo,
        menu_items=menu_repo,
        orders=order_repo,
        vouchers=voucher_repo,
        brands=brands_repo,
        items=items_repo,
    )

    # Seed demo shippers (mirror fulfillment_schema.sql seed) so the demo
    # shipper sign-in (SHP-001 / SHP-002) can accept dispatches out of the box.
    for s in (
        Shipper("SHP-001", "Le Minh Tuan", "0909888777", "59X3-123.45", 10.7780, 106.7015),
        Shipper("SHP-002", "Tran Hoang Nam", "0912333444", "59D2-987.65", 10.7810, 106.6950),
    ):
        bundle.deliveries.save_shipper(s)

    return bundle


# Export demo adapters for import compatibility
DemoMaps = DemoMaps
DemoPaymentGateway = DemoPaymentGateway
DemoOTP = DemoOTP