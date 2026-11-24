"""In-memory voucher repository for UC #3 (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.voucher import Voucher


@dataclass
class InMemoryVoucherRepository:
    vouchers: dict[str, Voucher] = field(default_factory=dict)

    def find_by_code(self, code: str) -> Voucher | None:
        return next((v for v in self.vouchers.values() if v.code == code), None)

    def save(self, voucher: Voucher) -> None:
        self.vouchers[voucher.code] = voucher
