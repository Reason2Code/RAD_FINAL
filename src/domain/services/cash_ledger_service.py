"""Cash-on-Delivery ledger and shift reconciliation service for UC #10 (author: 524H0023)."""
from __future__ import annotations

from decimal import Decimal

from ...data_access.repositories.repository_bundle import RepositoryBundle
from ..entities.cash_ledger_entry import CashLedgerEntry
from ..entities.money import COD_LIMIT_VND, money


class CashLedgerService:
    """Tracks shipper COD cash collections and enforces shift-end settlement (A-04 & A-05)."""

    def __init__(self, repositories: RepositoryBundle):
        self.repos = repositories

    def record_cod_collection(
        self, shipper_id: str, order_id: str, collected_amount: Decimal
    ) -> CashLedgerEntry:
        shipper = self.repos.deliveries.find_shipper(shipper_id)
        if shipper is None:
            raise ValueError(f"Shipper {shipper_id} not found")

        amount = money(collected_amount)
        if amount > COD_LIMIT_VND:
            raise ValueError(
                f"COD amount {amount} VND exceeds maximum allowed cap ({COD_LIMIT_VND} VND)"
            )

        shipper.credit_cod(amount)
        entry = CashLedgerEntry(
            shipper_id=shipper_id,
            order_id=order_id,
            amount_vnd=amount,
            entry_type="COLLECTION",
        )
        self.repos.deliveries.append_ledger_entry(entry)
        self.repos.deliveries.save_shipper(shipper)
        return entry

    def get_unremitted_balance(self, shipper_id: str) -> Decimal:
        shipper = self.repos.deliveries.find_shipper(shipper_id)
        if shipper is None:
            raise ValueError(f"Shipper {shipper_id} not found")
        return shipper.daily_cash_balance

    def lock_shift_if_unremitted(self, shipper_id: str) -> bool:
        """Locks shipper from new shifts when unremitted COD cash remains (Assumption A-05)."""
        shipper = self.repos.deliveries.find_shipper(shipper_id)
        if shipper is None:
            raise ValueError(f"Shipper {shipper_id} not found")
        if shipper.daily_cash_balance > money(0):
            shipper.shift_locked = True
            self.repos.deliveries.save_shipper(shipper)
            return True
        return False

    def reconcile_shift_cash(
        self, shipper_id: str, deposited_amount: Decimal
    ) -> CashLedgerEntry:
        shipper = self.repos.deliveries.find_shipper(shipper_id)
        if shipper is None:
            raise ValueError(f"Shipper {shipper_id} not found")

        amount = money(deposited_amount)
        shipper.clear_cash_balance(amount)
        receipt = CashLedgerEntry(
            shipper_id=shipper_id,
            order_id="SHIFT-RECONCILIATION",
            amount_vnd=amount,
            entry_type="RECONCILIATION",
        )
        self.repos.deliveries.append_ledger_entry(receipt)
        self.repos.deliveries.save_shipper(shipper)
        return receipt
