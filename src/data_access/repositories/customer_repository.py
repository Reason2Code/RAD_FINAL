"""In-memory customer repository for UC #1 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.customer_account import CustomerAccount
from ...domain.entities.customer_address import CustomerAddress


@dataclass
class InMemoryCustomerRepository:
    accounts: dict[str, CustomerAccount] = field(default_factory=dict)
    addresses: dict[str, CustomerAddress] = field(default_factory=dict)
    active_order_addresses: set[str] = field(default_factory=set)

    def exists_by_contact(self, contact: str) -> bool:
        return any(a.contact_identifier() == contact for a in self.accounts.values())

    def save_account(self, account: CustomerAccount) -> None:
        self.accounts[account.customer_id] = account

    def find_by_contact(self, contact: str) -> CustomerAccount | None:
        return next(
            (a for a in self.accounts.values() if a.contact_identifier() == contact), None
        )

    def find_by_id(self, customer_id: str) -> CustomerAccount | None:
        return self.accounts.get(customer_id)

    def is_tourist(self, customer_id: str) -> bool:
        customer = self.find_by_id(customer_id)
        return customer is not None and customer.__class__.__name__ == "ForeignTourist"

    def mark_active_order_address(self, address_id: str) -> None:
        self.active_order_addresses.add(address_id)

    def save_address(self, customer: CustomerAccount, address: CustomerAddress) -> None:
        self.addresses[address.address_id] = address
        self.save_account(customer)

    def has_active_orders_for_address(self, address_id: str) -> bool:
        return address_id in self.active_order_addresses
