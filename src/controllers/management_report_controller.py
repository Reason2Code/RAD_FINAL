"""Management and financial reporting controller (UC #16, author: 524H0006)."""
from __future__ import annotations

from ..domain.entities.cod_reconciliation_report import CodReconciliationReport
from ..domain.entities.hub_utilization_report import HubUtilizationReport
from ..domain.entities.sales_report import SalesReport
from ..domain.services.report_analytics_service import ReportAnalyticsService
from .report_filter_dto import ReportFilterDTO


class ManagementReportController:
    """Use-case façade for UC #16: Produce Management & Financial Reports."""

    def __init__(self, service: ReportAnalyticsService):
        self.service = service

    def generate_sales_report(
        self, filters: ReportFilterDTO | None = None
    ) -> SalesReport:
        dto = filters or ReportFilterDTO()
        return self.service.generate_sales_report(
            hub_id=dto.hub_id,
            brand_id=dto.brand_id,
            start_date=dto.start_date,
            end_date=dto.end_date,
        )

    def generate_hub_utilization_report(
        self, filters: ReportFilterDTO | None = None
    ) -> list[HubUtilizationReport]:
        dto = filters or ReportFilterDTO()
        return self.service.generate_hub_utilization_report(
            hub_id=dto.hub_id,
            start_date=dto.start_date,
            end_date=dto.end_date,
        )

    def generate_cod_reconciliation_report(
        self, filters: ReportFilterDTO | None = None
    ) -> CodReconciliationReport:
        dto = filters or ReportFilterDTO()
        return self.service.generate_cod_reconciliation_report(
            hub_id=dto.hub_id,
            remitted_cash_amount=dto.remitted_cash_amount,
            start_date=dto.start_date,
            end_date=dto.end_date,
        )

    def run_daily_cutoff_audit(
        self, filters: ReportFilterDTO | None = None
    ) -> CodReconciliationReport:
        dto = filters or ReportFilterDTO()
        return self.service.run_daily_cutoff_audit(
            hub_id=dto.hub_id,
            remitted_cash_amount=dto.remitted_cash_amount if dto.remitted_cash_amount is not None else 0,
            start_date=dto.start_date,
            end_date=dto.end_date,
        )

    def list_archived_ledgers(self, hub_id: str | None = None) -> list[CodReconciliationReport]:
        return self.service.list_archived_ledgers(hub_id=hub_id)
