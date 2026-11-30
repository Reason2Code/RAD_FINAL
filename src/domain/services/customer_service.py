"""Customer registration and address management service (UC #1, author 524H0003)."""
from __future__ import annotations

from uuid import uuid4

from ..entities.customer_account import CustomerAccount
from ..entities.customer_address import CustomerAddress
from ..entities.customer_enums import AccountState, AddressType
from ..entities.foreign_tourist import ForeignTourist
from ..entities.local_customer import LocalCustomer
from .otp_challenge import OTPChallenge


class CustomerService:
    """Application-independent business rules for UC #1."""

    def __init__(self, customer_repository, otp_adapter, geocoder=None):
        self.customer_repository = customer_repository
        self.otp_adapter = otp_adapter
        self.geocoder = geocoder
        self._challenges: dict[str, OTPChallenge] = {}

    def register_local(self, full_name: str, phone: str, password_hash: str) -> CustomerAccount:
        if not LocalCustomer(full_name=full_name, password_hash=password_hash, phone_number=phone).validate_identity():
            raise ValueError("Phone must be a 10-digit Vietnamese number starting with 0")
        if self.customer_repository.exists_by_contact(phone):
            raise ValueError("Phone number is already registered")
        customer = LocalCustomer(full_name=full_name, password_hash=password_hash, phone_number=phone)
        self.customer_repository.save_account(customer)
        self._send_challenge(customer)
        return customer

    def register_tourist(
        self,
        full_name: str,
        email: str,
        passport: str,
        hotel_address: str,
        password_hash: str,
    ) -> CustomerAccount:
        candidate = ForeignTourist(
            full_name=full_name,
            password_hash=password_hash,
            email=email,
            passport_number=passport,
            hotel_address=hotel_address,
        )
        if not candidate.validate_identity():
            raise ValueError("Email, passport (6-12 alphanumeric) and hotel address are required")
        if self.customer_repository.exists_by_contact(email):
            raise ValueError("Email is already registered")
        self.customer_repository.save_account(candidate)
        self._send_challenge(candidate)
        return candidate

    def _send_challenge(self, customer: CustomerAccount) -> None:
        contact = customer.contact_identifier()
        code = self.otp_adapter.send_otp(contact, "SMS" if isinstance(customer, LocalCustomer) else "EMAIL")
        challenge = OTPChallenge(challenge_id=str(uuid4()), contact=contact, code=code)
        self._challenges[contact] = challenge

    def verify_otp(self, contact: str, code: str) -> CustomerAccount:
        challenge = self._challenges.get(contact)
        customer = self.customer_repository.find_by_contact(contact)
        if customer is None:
            raise ValueError("Customer not found")
        if challenge is None:
            raise ValueError("OTP expired or maximum attempts exceeded")
        if not self.otp_adapter.validate_otp(contact, code, challenge.code):
            challenge.attempts += 1
            if challenge.attempts >= 3:
                del self._challenges[contact]
                raise ValueError("OTP expired or maximum attempts exceeded")
            raise ValueError("Invalid OTP")
        customer.activate_account()
        self.customer_repository.save_account(customer)
        del self._challenges[contact]
        return customer

    def add_address(
        self,
        customer_id: str,
        street: str,
        district: str,
        location_type: AddressType = AddressType.HOME,
        is_default: bool = False,
        delivery_note: str = "",
    ) -> CustomerAddress:
        customer = self._active_customer(customer_id)
        address = CustomerAddress(
            street=street,
            district=district,
            location_type=location_type,
            is_default=is_default,
            delivery_note=delivery_note,
        )
        if self.geocoder:
            address.latitude, address.longitude = self.geocoder.geocode(street, district)
        customer.add_address(address)
        self.customer_repository.save_address(customer, address)
        return address

    def list_addresses(self, customer_id: str) -> list[CustomerAddress]:
        return self._active_customer(customer_id).active_addresses()

    def update_address(self, customer_id: str, address_id: str, **changes) -> CustomerAddress:
        customer = self._active_customer(customer_id)
        address = next((a for a in customer.active_addresses() if a.address_id == address_id), None)
        if address is None:
            raise ValueError("Address not found")
        for key, value in changes.items():
            if not hasattr(address, key):
                raise ValueError(f"Unknown address field: {key}")
            setattr(address, key, value)
        if "is_default" in changes:
            if changes["is_default"]:
                customer.set_default_address(address_id)
            else:
                address.is_default = False
                if not any(a.is_default for a in customer.active_addresses()):
                    others = [a for a in customer.active_addresses() if a.address_id != address_id]
                    if others:
                        others[0].is_default = True
        self.customer_repository.save_address(customer, address)
        return address

    def archive_address(self, customer_id: str, address_id: str) -> CustomerAddress:
        customer = self._active_customer(customer_id)
        if self.customer_repository.has_active_orders_for_address(address_id):
            raise ValueError("Address is referenced by an active order")
        address = customer.archive_address(address_id)
        self.customer_repository.save_address(customer, address)
        return address

    def _active_customer(self, customer_id: str) -> CustomerAccount:
        customer = self.customer_repository.find_by_id(customer_id)
        if customer is None or customer.account_state is not AccountState.ACTIVE:
            raise ValueError("Customer is not active")
        return customer

    def authenticate(self, contact: str, password_hash: str) -> CustomerAccount:
        customer = self.customer_repository.find_by_contact(contact.strip())
        if customer is None:
            raise ValueError("Account not found for this phone number or email")
        if customer.account_state is not AccountState.ACTIVE:
            raise ValueError(f"Account is {customer.account_state.value}; please verify OTP first")
        if customer.password_hash != password_hash:
            raise ValueError("Invalid password")
        return customer

    def resend_otp(self, contact: str) -> str:
        customer = self.customer_repository.find_by_contact(contact.strip())
        if customer is None:
            raise ValueError("Customer not found for OTP resend")
        self._send_challenge(customer)
        return self._challenges[customer.contact_identifier()].code
