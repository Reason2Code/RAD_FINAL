"""In-memory delivery and cash ledger repository for UC #10 (author: 524H0023)."""
from __future__ import annotations

from dataclasses import dataclass, field

from ...domain.entities.cash_ledger_entry import CashLedgerEntry
from ...domain.entities.delivery_assignment import DeliveryAssignment
from ...domain.entities.shipper import Shipper


@dataclass
class InMemoryDeliveryRepository:
    """Stores shippers, delivery assignments, and COD ledger entries in memory."""

    shippers: dict[str, Shipper] = field(default_factory=dict)
    assignments: dict[str, DeliveryAssignment] = field(default_factory=dict)
    ledger_entries: list[CashLedgerEntry] = field(default_factory=list)

    def save_shipper(self, shipper: Shipper) -> str:
        self.shippers[shipper.shipper_id] = shipper
        return shipper.shipper_id

    def find_shipper(self, shipper_id: str) -> Shipper | None:
        return self.shippers.get(shipper_id)

    def list_available_shippers(self) -> list[Shipper]:
        return [s for s in self.shippers.values() if s.can_accept_job()]

    def save_assignment(self, assignment: DeliveryAssignment) -> str:
        self.assignments[assignment.assignment_id] = assignment
        return assignment.assignment_id

    def find_assignment(self, assignment_id: str) -> DeliveryAssignment | None:
        return self.assignments.get(assignment_id)

    def find_assignment_by_order(self, order_id: str) -> DeliveryAssignment | None:
        for assignment in self.assignments.values():
            if assignment.order_id == order_id:
                return assignment
        return None

    def list_assignments(self) -> list[DeliveryAssignment]:
        return list(self.assignments.values())

    def append_ledger_entry(self, entry: CashLedgerEntry) -> str:
        self.ledger_entries.append(entry)
        return entry.entry_id

    def list_ledger_for_shipper(self, shipper_id: str) -> list[CashLedgerEntry]:
        return [e for e in self.ledger_entries if e.shipper_id == shipper_id]
