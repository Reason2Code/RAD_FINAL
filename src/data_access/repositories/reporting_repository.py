"""In-memory reporting repository for UC #16 (author: 524H0006)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone

from ...domain.entities.cod_reconciliation_report import CodReconciliationReport
from ...domain.entities.hub import Hub
from ...domain.entities.order_aggregate import Order


@dataclass
class InMemoryReportingRepository:
    order_repository: object
    hub_repository: object
    brand_repository: object | None = None
    archived_ledgers: dict[str, CodReconciliationReport] = field(default_factory=dict)

    def query_orders(
        self,
        hub_id: str | None = None,
        brand_id: str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> list[Order]:
        norm_start = self._normalize_dt(start_date)
        norm_end = self._normalize_dt(end_date)

        results: list[Order] = []
        for order in self.order_repository.orders.values():
            order_dt = self._normalize_dt(order.created_at)
            if hub_id is not None and order.hub_id != hub_id:
                continue
            if brand_id is not None and brand_id not in order.brand_ids():
                continue
            if norm_start is not None and order_dt < norm_start:
                continue
            if norm_end is not None and order_dt > norm_end:
                continue
            results.append(order)
        return results

    def list_hubs(self, hub_id: str | None = None) -> list[Hub]:
        if hub_id is not None:
            hub = self.hub_repository.find_by_id(hub_id)
            return [hub] if hub is not None else []
        return list(self.hub_repository.hubs.values())

    def resolve_brand_label(self, brand_id: str) -> str:
        if self.brand_repository is not None:
            brand = self.brand_repository.find_by_id(brand_id)
            if brand is not None:
                return brand.brand_name
        return brand_id

    def save_ledger_snapshot(self, report: CodReconciliationReport) -> None:
        self.archived_ledgers[report.snapshot_id] = report

    def list_ledger_snapshots(self, hub_id: str | None = None) -> list[CodReconciliationReport]:
        snapshots = list(self.archived_ledgers.values())
        if hub_id is not None:
            return [s for s in snapshots if s.hub_id == hub_id]
        return snapshots

    @staticmethod
    def _normalize_dt(value: datetime | None) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)
