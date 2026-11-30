"""Abstract customer account entity for UC #1 (author: 524H0003)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from .customer_address import CustomerAddress
from .customer_enums import AccountState


@dataclass
class CustomerAccount(ABC):
    """Base customer identity. Specialized by LocalCustomer and ForeignTourist."""

    full_name: str
    password_hash: str
    preferred_lang: str = "vi"
    customer_id: str = field(default_factory=lambda: str(uuid4()))
    account_state: AccountState = AccountState.PENDING_OTP
    addresses: list[CustomerAddress] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    @abstractmethod
    def contact_identifier(self) -> str:
        """Return the unique contact key used for OTP delivery and lookup."""

    @abstractmethod
    def validate_identity(self) -> bool:
        """Validate customer-type-specific identity fields."""

    def activate_account(self) -> None:
        if self.account_state is not AccountState.PENDING_OTP:
            raise ValueError("Only PENDING_OTP accounts can be activated")
        self.account_state = AccountState.ACTIVE

    def suspend(self) -> None:
        self.account_state = AccountState.SUSPENDED

    def reactivate(self) -> None:
        if self.account_state is AccountState.SUSPENDED:
            self.account_state = AccountState.ACTIVE

    def add_address(self, address: CustomerAddress) -> None:
        if not address.street.strip() or not address.district.strip():
            raise ValueError("Street and district are required")
        if address.is_archived:
            raise ValueError("Cannot add an archived address")
        had_active_address = bool(self.active_addresses())
        self.addresses.append(address)
        if address.is_default or not had_active_address:
            self.set_default_address(address.address_id)

    def active_addresses(self) -> list[CustomerAddress]:
        return [address for address in self.addresses if not address.is_archived]

    def set_default_address(self, address_id: str) -> None:
        matches = [a for a in self.active_addresses() if a.address_id == address_id]
        if not matches:
            raise ValueError("Address not found or archived")
        for address in self.active_addresses():
            address.is_default = address.address_id == address_id

    def archive_address(self, address_id: str) -> CustomerAddress:
        active = self.active_addresses()
        target = next((a for a in active if a.address_id == address_id), None)
        if target is None:
            raise ValueError("Address not found or already archived")
        if len(active) == 1:
            raise ValueError("At least one active delivery address is required")
        was_default = target.is_default
        target.archive()
        if was_default:
            replacement = min(self.active_addresses(), key=lambda a: a.created_at)
            for address in self.active_addresses():
                address.is_default = address.address_id == replacement.address_id
        return target

    def default_address(self) -> CustomerAddress | None:
        return next((a for a in self.active_addresses() if a.is_default), None)
