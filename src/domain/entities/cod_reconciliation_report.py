"""COD cash reconciliation and immutable audit snapshot for UC #16 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

from .money import money
from .report_enums import ReconciliationStatus, ReportGenerationState


@dataclass
class CodReconciliationReport:
    hub_id: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    total_cod_orders: int = 0
    expected_cod_amount: Decimal = money(0)
    collected_cod_amount: Decimal = money(0)
    remitted_cash_amount: Decimal = money(0)
    variance_amount: Decimal = money(0)
    status: ReconciliationStatus = ReconciliationStatus.NO_COD_TRANSACTIONS
    state: ReportGenerationState = ReportGenerationState.REPORT_RENDERED
    is_locked_in_ledger: bool = False
    snapshot_id: str = field(default_factory=lambda: str(uuid4()))
    archived_at: datetime | None = None
    generated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def lock_daily_cutoff(self) -> None:
        """Archive settled COD audit into immutable financial ledger (Daily Cutoff)."""
        if self.is_locked_in_ledger:
            raise ValueError("This COD reconciliation snapshot is already locked in the ledger.")
        self.is_locked_in_ledger = True
        self.state = ReportGenerationState.ARCHIVED_LEDGER
        self.archived_at = datetime.now(timezone.utc)
