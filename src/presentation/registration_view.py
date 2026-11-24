"""Registration CLI view for UC #1 (author: 524H0003)."""
from __future__ import annotations

from ..controllers.address_dto import AddressDTO
from ..controllers.customer_controller import CustomerAccountController
from ..domain.entities.customer_account import CustomerAccount
from ..domain.entities.customer_address import CustomerAddress
from ..domain.entities.customer_enums import AddressType


class RegistrationView:
    """Boundary for UC #1: customer registration and address management."""

    def __init__(self, controller: CustomerAccountController):
        self.controller = controller

    def run_registration(self) -> CustomerAccount:
        print("\n=== SaigonBite Customer Registration ===")
        print("1. Local Resident (+84 phone)")
        print("2. Foreign Tourist (passport + hotel)")
        choice = input("Select type [1/2]: ").strip()

        full_name = input("Full name: ").strip()
        password = input("Password: ").strip()

        if choice == "1":
            phone = input("Phone (+84, e.g., 0901234567): ").strip()
            customer = self.controller.register_local(full_name, phone, password)
            print(f"OTP sent to {phone}. Check your messages.")
        else:
            email = input("Email: ").strip()
            passport = input("Passport number: ").strip()
            hotel = input("Hotel address: ").strip()
            customer = self.controller.register_tourist(full_name, email, passport, hotel, password)
            print(f"OTP sent to {email}. Check your inbox.")

        otp = input("Enter 6-digit OTP: ").strip()
        customer = self.controller.verify_otp(customer.contact_identifier(), otp)
        print(f"Account activated! Welcome, {customer.full_name}")

        self.run_add_address(customer)
        return customer

    def run_add_address(self, customer: CustomerAccount) -> CustomerAddress:
        print("\n--- Add Delivery Address ---")
        street = input("Street: ").strip()
        district = input("District: ").strip()
        print("Location type: 1=HOME, 2=OFFICE, 3=HOTEL")
        loc_map = {"1": AddressType.HOME, "2": AddressType.OFFICE, "3": AddressType.HOTEL}
        loc_choice = input("Type [1/2/3]: ").strip()
        location_type = loc_map.get(loc_choice, AddressType.HOME)
        note = input("Delivery note (optional): ").strip()

        address = self.controller.add_address(
            customer.customer_id,
            AddressDTO(street=street, district=district, location_type=location_type, is_default=True, delivery_note=note),
        )
        print(f"Address saved (ID: {address.address_id[:8]}...). Default: {address.is_default}")
        return address

    def show_addresses(self, customer: CustomerAccount) -> None:
        print("\n--- Your Addresses ---")
        for addr in self.controller.list_addresses(customer.customer_id):
            default = " ★ DEFAULT" if addr.is_default else ""
            print(f"  {addr.street}, {addr.district} [{addr.location_type.value}]{default}")
