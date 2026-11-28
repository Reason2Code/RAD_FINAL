"""Management and financial reporting analytics service for UC #16 (author: 524H0006)."""
from __future__ import annotations

from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP

from ..entities.cod_reconciliation_report import CodReconciliationReport
from ..entities.hub_utilization_report import HubUtilizationReport
from ..entities.money import money
from ..entities.order_enums import OrderState, PaymentMethod, PaymentState
from ..entities.report_enums import ReconciliationStatus
from ..entities.sales_report import SalesReport


class ReportAnalyticsService:
    """Domain analytics service for UC #16: Produce Management & Financial Reports."""

    _EXCLUDED_DRAFT_STATES = {
        OrderState.BUILDING_CART.value,
        OrderState.PRICED.value,
        OrderState.AWAITING_PAYMENT.value,
    }
    _CANCELLED_OR_FAILED_STATES = {
        OrderState.CANCELLED.value,
        "FAILED_DELIVERY",
        "AUTO_REJECTED",
    }

    def __init__(self, reporting_repository):
        self.reporting_repository = reporting_repository

    def generate_sales_report(
        self,
        hub_id: str | None = None,
        brand_id: str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> SalesReport:
        self._validate_date_range(start_date, end_date)
        if hub_id is not None and not self.reporting_repository.list_hubs(hub_id):
            raise ValueError(f"Hub '{hub_id}' not found.")

        raw_orders = self.reporting_repository.query_orders(
            hub_id=hub_id,
            brand_id=brand_id,
            start_date=start_date,
            end_date=end_date,
        )
        submitted_orders = [
            o for o in raw_orders if self._state_val(o.state) not in self._EXCLUDED_DRAFT_STATES
        ]

        gross_food = money(0)
        delivery_fees = money(0)
        voucher_discounts = money(0)
        net_revenue = money(0)
        revenue_by_brand: dict[str, Decimal] = {}
        quantity_by_item: dict[str, int] = {}
        fulfilled_count = 0
        cancelled_count = 0

        for order in submitted_orders:
            state_val = self._state_val(order.state)
            if state_val in self._CANCELLED_OR_FAILED_STATES:
                cancelled_count += 1
                continue

            fulfilled_count += 1
            if brand_id is None:
                gross_food += money(order.food_subtotal)
                delivery_fees += money(order.delivery_fee)
                voucher_discounts += money(order.voucher_discount)
                net_revenue += money(order.grand_total())

            for item in order.items:
                if brand_id is not None and item.brand_id != brand_id:
                    continue
                line_amt = item.line_total()
                if brand_id is not None:
                    gross_food += line_amt
                    net_revenue += line_amt

                label = self.reporting_repository.resolve_brand_label(item.brand_id)
                revenue_by_brand[label] = money(revenue_by_brand.get(label, money(0)) + line_amt)
                quantity_by_item[item.name] = quantity_by_item.get(item.name, 0) + item.quantity

        return SalesReport(
            hub_id=hub_id,
            brand_id=brand_id,
            start_date=start_date,
            end_date=end_date,
            total_orders=len(submitted_orders),
            fulfilled_or_placed_orders=fulfilled_count,
            cancelled_or_failed_orders=cancelled_count,
            gross_food_subtotal=money(gross_food),
            total_delivery_fees=money(delivery_fees),
            total_voucher_discounts=money(voucher_discounts),
            net_revenue=money(net_revenue),
            revenue_by_brand=revenue_by_brand,
            quantity_by_item=quantity_by_item,
        )

    def generate_hub_utilization_report(
        self,
        hub_id: str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> list[HubUtilizationReport]:
        self._validate_date_range(start_date, end_date)
        hubs = self.reporting_repository.list_hubs(hub_id)
        if hub_id is not None and not hubs:
            raise ValueError(f"Hub '{hub_id}' not found.")

        reports: list[HubUtilizationReport] = []
        for hub in hubs:
            hub_orders = [
                o
                for o in self.reporting_repository.query_orders(
                    hub_id=hub.hub_id,
                    start_date=start_date,
                    end_date=end_date,
                )
                if self._state_val(o.state) not in self._EXCLUDED_DRAFT_STATES
            ]
            util_pct = (hub.utilization() * Decimal("100")).quantize(
                Decimal("0.01"), rounding=ROUND_HALF_UP
            )
            reports.append(
                HubUtilizationReport(
                    hub_id=hub.hub_id,
                    hub_name=hub.name,
                    district=hub.district,
                    active_orders=hub.active_orders,
                    max_capacity=hub.capacity,
                    period_order_count=len(hub_orders),
                    utilization_percent=util_pct,
                    is_busy=hub.is_busy(),
                )
            )
        return reports

    def generate_cod_reconciliation_report(
        self,
        hub_id: str | None = None,
        remitted_cash_amount: Decimal | int | str | None = None,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> CodReconciliationReport:
        self._validate_date_range(start_date, end_date)
        if hub_id is not None and not self.reporting_repository.list_hubs(hub_id):
            raise ValueError(f"Hub '{hub_id}' not found.")

        orders = self.reporting_repository.query_orders(
            hub_id=hub_id,
            start_date=start_date,
            end_date=end_date,
        )

        cod_orders = [
            o
            for o in orders
            if o.payment is not None
            and o.payment.method == PaymentMethod.COD
            and self._state_val(o.state) not in self._EXCLUDED_DRAFT_STATES
            and self._state_val(o.state) not in self._CANCELLED_OR_FAILED_STATES
        ]

        expected_cod = money(sum((o.payment.amount for o in cod_orders), money(0)))
        collected_cod = money(
            sum(
                (
                    o.payment.amount
                    for o in cod_orders
                    if o.payment.state == PaymentState.COD_COLLECTED
                ),
                money(0),
            )
        )

        # If remitted_cash_amount is not explicitly passed, compare expected COD vs collected COD
        remitted = (
            money(remitted_cash_amount) if remitted_cash_amount is not None else collected_cod
        )
        if remitted < 0:
            raise ValueError("Remitted cash amount cannot be negative.")

        baseline = collected_cod if collected_cod > 0 else expected_cod
        variance = money(baseline - remitted)

        if not cod_orders:
            status = ReconciliationStatus.NO_COD_TRANSACTIONS
        elif variance == 0:
            status = ReconciliationStatus.RECONCILED
        else:
            status = ReconciliationStatus.VARIANCE_DETECTED

        return CodReconciliationReport(
            hub_id=hub_id,
            start_date=start_date,
            end_date=end_date,
            total_cod_orders=len(cod_orders),
            expected_cod_amount=expected_cod,
            collected_cod_amount=collected_cod,
            remitted_cash_amount=remitted,
            variance_amount=variance,
            status=status,
        )

    def run_daily_cutoff_audit(
        self,
        hub_id: str | None = None,
        remitted_cash_amount: Decimal | int | str = 0,
        start_date: datetime | None = None,
        end_date: datetime | None = None,
    ) -> CodReconciliationReport:
        """Execute Daily Cutoff temporal trigger and persist immutable audit snapshot."""
        report = self.generate_cod_reconciliation_report(
            hub_id=hub_id,
            remitted_cash_amount=remitted_cash_amount,
            start_date=start_date,
            end_date=end_date,
        )
        report.lock_daily_cutoff()
        self.reporting_repository.save_ledger_snapshot(report)
        return report

    def list_archived_ledgers(self, hub_id: str | None = None) -> list[CodReconciliationReport]:
        return self.reporting_repository.list_ledger_snapshots(hub_id=hub_id)

    @classmethod
    def _validate_date_range(cls, start_date: datetime | None, end_date: datetime | None) -> None:
        if start_date is not None and end_date is not None:
            if cls._normalize_dt(start_date) > cls._normalize_dt(end_date):
                raise ValueError("Start date cannot be later than end date.")

    @staticmethod
    def _normalize_dt(value: datetime) -> datetime:
        from datetime import timezone

        if value.tzinfo is None:
            return value.replace(tzinfo=timezone.utc)
        return value.astimezone(timezone.utc)

    @staticmethod
    def _state_val(state: object) -> str:
        return state.value if hasattr(state, "value") else str(state)
