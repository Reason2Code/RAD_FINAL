"""Tests for UC #1: Register Customer & Manage Addresses (author: 524H0003)."""
from __future__ import annotations

import pytest

from src.controllers.address_dto import AddressDTO
from src.controllers.customer_controller import CustomerAccountController
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AccountState, AddressType
from src.domain.entities.foreign_tourist import ForeignTourist
from src.domain.entities.local_customer import LocalCustomer
from src.domain.services.customer_service import CustomerService
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository


class DemoOTP:
    def send_otp(self, contact, channel):
        return "123456"

    def validate_otp(self, contact, code, expected):
        return code == expected


@pytest.fixture
def service():
    repo = InMemoryCustomerRepository()
    return CustomerService(customer_repository=repo, otp_adapter=DemoOTP())


@pytest.fixture
def controller(service):
    return CustomerAccountController(service)


def test_local_customer_registration_and_activation(controller):
    customer = controller.register_local("Nguyen Van A", "0901234567", "hash123")
    assert customer.account_state == AccountState.PENDING_OTP
    assert customer.phone_number == "0901234567"

    activated = controller.verify_otp("0901234567", "123456")
    assert activated.account_state == AccountState.ACTIVE
    assert activated.customer_id == customer.customer_id


def test_tourist_customer_registration_and_activation(controller):
    customer = controller.register_tourist(
        "John Doe", "john@example.com", "A1234567", "Hotel Majestic", "hash123"
    )
    assert customer.account_state == AccountState.PENDING_OTP
    assert customer.email == "john@example.com"

    activated = controller.verify_otp("john@example.com", "123456")
    assert activated.account_state == AccountState.ACTIVE


def test_duplicate_phone_rejected(controller):
    controller.register_local("User One", "0901234567", "hash1")
    with pytest.raises(ValueError, match="already registered"):
        controller.register_local("User Two", "0901234567", "hash2")


def test_invalid_phone_format_rejected(controller):
    with pytest.raises(ValueError, match="10-digit"):
        controller.register_local("Bad Phone", "12345", "hash")


def test_add_address_sets_default_when_first(controller):
    customer = controller.register_local("Test User", "0901111111", "hash")
    controller.verify_otp("0901111111", "123456")

    addr = controller.add_address(
        customer.customer_id,
        AddressDTO(street="123 Le Loi", district="District 1", location_type=AddressType.HOME),
    )
    assert addr.is_default is True
    assert len(controller.list_addresses(customer.customer_id)) == 1


def test_add_second_address_not_default_by_default(controller):
    customer = controller.register_local("Test User", "0902222222", "hash")
    controller.verify_otp("0902222222", "123456")

    controller.add_address(
        customer.customer_id,
        AddressDTO(street="First", district="D1", location_type=AddressType.HOME),
    )
    addr2 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="Second", district="D2", location_type=AddressType.OFFICE),
    )
    assert addr2.is_default is False
    addrs = controller.list_addresses(customer.customer_id)
    assert sum(1 for a in addrs if a.is_default) == 1


def test_set_address_default_explicitly(controller):
    customer = controller.register_local("Test User", "0903333333", "hash")
    controller.verify_otp("0903333333", "123456")

    a1 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="First", district="D1", location_type=AddressType.HOME),
    )
    a2 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="Second", district="D2", location_type=AddressType.OFFICE),
    )
    updated = controller.update_address(customer.customer_id, a2.address_id, is_default=True)
    assert updated.is_default is True
    addrs = controller.list_addresses(customer.customer_id)
    assert sum(1 for a in addrs if a.is_default) == 1
    # Find the default address
    default_addr = next(a for a in addrs if a.is_default)
    assert default_addr.address_id == a2.address_id


def test_archive_address_removes_from_active(controller):
    customer = controller.register_local("Test User", "0904444444", "hash")
    controller.verify_otp("0904444444", "123456")

    a1 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="First", district="D1", location_type=AddressType.HOME),
    )
    a2 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="Second", district="D2", location_type=AddressType.OFFICE),
    )
    archived = controller.archive_address(customer.customer_id, a1.address_id)
    assert archived.is_archived is True
    active = controller.list_addresses(customer.customer_id)
    assert len(active) == 1
    assert active[0].address_id == a2.address_id
    assert active[0].is_default is True


def test_cannot_archive_last_address(controller):
    customer = controller.register_local("Test User", "0905555555", "hash")
    controller.verify_otp("0905555555", "123456")

    a1 = controller.add_address(
        customer.customer_id,
        AddressDTO(street="Only", district="D1", location_type=AddressType.HOME),
    )
    with pytest.raises(ValueError, match="At least one active"):
        controller.archive_address(customer.customer_id, a1.address_id)


def test_tourist_defaults_to_english(controller):
    customer = controller.register_tourist(
        "Tourist", "tourist@example.com", "P123456", "Hotel", "hash"
    )
    assert customer.preferred_lang == "en"


def test_local_customer_defaults_to_vietnamese(controller):
    customer = controller.register_local("Local", "0906666666", "hash")
    assert customer.preferred_lang == "vi"


def test_identity_validation_local_customer():
    valid = LocalCustomer(full_name="A", password_hash="h", phone_number="0901234567").validate_identity()
    assert valid is True
    invalid = LocalCustomer(full_name="A", password_hash="h", phone_number="123").validate_identity()
    assert invalid is False


def test_identity_validation_tourist():
    valid = ForeignTourist(
        full_name="A", password_hash="h", email="a@b.com", passport_number="A12345", hotel_address="Hotel"
    ).validate_identity()
    assert valid is True
    invalid = ForeignTourist(
        full_name="A", password_hash="h", email="bad", passport_number="A12345", hotel_address="Hotel"
    ).validate_identity()
    assert invalid is False


def test_address_archive_soft_delete():
    addr = CustomerAddress(street="S", district="D", location_type=AddressType.HOME)
    assert addr.is_archived is False
    addr.archive()
    assert addr.is_archived is True
    assert addr.is_default is False
    assert addr.archived_at is not None


def test_address_hotel_location():
    hotel = CustomerAddress(street="S", district="D", location_type=AddressType.HOTEL)
    assert hotel.is_hotel_location() is True
    home = CustomerAddress(street="S", district="D", location_type=AddressType.HOME)
    assert home.is_hotel_location() is False


def test_customer_suspend_reactivate(controller):
    customer = controller.register_local("Test", "0907777777", "hash")
    controller.verify_otp("0907777777", "123456")
    customer.suspend()
    assert customer.account_state == AccountState.SUSPENDED
    customer.reactivate()
    assert customer.account_state == AccountState.ACTIVE


def test_otp_max_attempts(controller):
    customer = controller.register_local("Test", "0908888888", "hash")
    with pytest.raises(ValueError, match="Invalid OTP"):
        controller.verify_otp("0908888888", "wrong")
    with pytest.raises(ValueError, match="Invalid OTP"):
        controller.verify_otp("0908888888", "wrong")
    with pytest.raises(ValueError, match="expired|maximum attempts"):
        controller.verify_otp("0908888888", "wrong")


def test_address_update_fields(controller):
    customer = controller.register_local("Test", "0909999999", "hash")
    controller.verify_otp("0909999999", "123456")
    addr = controller.add_address(
        customer.customer_id,
        AddressDTO(street="Old", district="D1", location_type=AddressType.HOME),
    )
    updated = controller.update_address(
        customer.customer_id,
        addr.address_id,
        street="New Street",
        district="New District",
        location_type=AddressType.OFFICE,
        delivery_note="Updated note",
    )
    assert updated.street == "New Street"
    assert updated.district == "New District"
    assert updated.location_type == AddressType.OFFICE
    assert updated.delivery_note == "Updated note"


def test_address_update_unknown_field_rejected(controller):
    customer = controller.register_local("Test", "0910000000", "hash")
    controller.verify_otp("0910000000", "123456")
    addr = controller.add_address(
        customer.customer_id,
        AddressDTO(street="S", district="D", location_type=AddressType.HOME),
    )
    with pytest.raises(ValueError, match="Unknown address field"):
        controller.update_address(customer.customer_id, addr.address_id, unknown_field="x")


def test_address_archive_referenced_by_active_order(controller):
    customer = controller.register_local("Test", "0911111111", "hash")
    controller.verify_otp("0911111111", "123456")
    addr = controller.add_address(
        customer.customer_id,
        AddressDTO(street="S", district="D", location_type=AddressType.HOME),
    )
    controller.service.customer_repository.mark_active_order_address(addr.address_id)
    with pytest.raises(ValueError, match="active order"):
        controller.archive_address(customer.customer_id, addr.address_id)