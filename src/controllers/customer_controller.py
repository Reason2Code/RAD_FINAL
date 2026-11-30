"""Customer registration and address management controller (UC #1, author 524H0003)."""
from __future__ import annotations

from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.customer_address import CustomerAddress
from ..domain.services.customer_service import CustomerService
from .address_dto import AddressDTO


class CustomerAccountController:
    """Use-case façade for UC #1: Register Customer & Manage Addresses."""

    def __init__(self, service: CustomerService):
        self.service = service

    def register_local(self, full_name: str, phone: str, password_hash: str) -> CustomerAccount:
        return self.service.register_local(full_name, phone, password_hash)

    def register_tourist(
        self,
        full_name: str,
        email: str,
        passport: str,
        hotel_address: str,
        password_hash: str,
    ) -> CustomerAccount:
        return self.service.register_tourist(full_name, email, passport, hotel_address, password_hash)

    def verify_otp(self, contact: str, code: str) -> CustomerAccount:
        return self.service.verify_otp(contact, code)

    def login(self, contact: str, password_hash: str) -> CustomerAccount:
        return self.service.authenticate(contact, password_hash)

    def resend_otp(self, contact: str) -> str:
        return self.service.resend_otp(contact)

    def add_address(self, customer_id: str, dto: AddressDTO) -> CustomerAddress:
        return self.service.add_address(
            customer_id,
            dto.street,
            dto.district,
            dto.location_type,
            dto.is_default,
            dto.delivery_note,
        )

    def list_addresses(self, customer_id: str) -> list[CustomerAddress]:
        return self.service.list_addresses(customer_id)

    def update_address(self, customer_id: str, address_id: str, **changes) -> CustomerAddress:
        return self.service.update_address(customer_id, address_id, **changes)

    def archive_address(self, customer_id: str, address_id: str) -> CustomerAddress:
        return self.service.archive_address(customer_id, address_id)