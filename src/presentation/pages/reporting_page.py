"""Management & financial reports page integrating UC #16 into SaigonBite Layout (author: 524H0006)."""
from __future__ import annotations

from ...controllers.management_report_controller import ManagementReportController
from ..components.base_page import BasePage
from ..components.layout import Layout
from ..reporting_dashboard_view import ReportingDashboardView


class ReportingPage(BasePage):
    """BasePage wrapper mounting ReportingDashboardView inside the shared Layout."""

    def __init__(self, layout: Layout, controller: ManagementReportController):
        super().__init__(layout)
        self._view = ReportingDashboardView(controller)

    def build(self) -> None:
        self._view.build()
