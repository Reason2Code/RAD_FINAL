"""Local Vietnamese customer entity for UC #1 (author: 524H0003)."""
from __future__ import annotations

import re
from dataclasses import dataclass

from .customer_account import CustomerAccount

PHONE_PATTERN = re.compile(r"^0\d{9}$")


@dataclass
class LocalCustomer(CustomerAccount):
    """Vietnamese resident identified by a +84 mobile number."""

    phone_number: str = ""

    def contact_identifier(self) -> str:
        return self.phone_number

    def validate_identity(self) -> bool:
        return bool(PHONE_PATTERN.fullmatch(self.phone_number))
