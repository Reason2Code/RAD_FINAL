"""Foreign tourist customer entity for UC #1 (author: 524H0003)."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .customer_account import CustomerAccount

PASSPORT_PATTERN = re.compile(r"^[A-Z0-9]{6,12}$")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@dataclass
class ForeignTourist(CustomerAccount):
    """International tourist identified by passport and hotel address."""

    email: str = ""
    passport_number: str = ""
    hotel_address: str = ""
    preferred_lang: str = "en"

    def contact_identifier(self) -> str:
        return self.email

    def validate_identity(self) -> bool:
        return bool(
            EMAIL_PATTERN.fullmatch(self.email)
            and PASSPORT_PATTERN.fullmatch(self.passport_number)
            and self.hotel_address.strip()
        )
