"""Tests for UC #16: Produce Management & Financial Reports (author: 524H0006)."""
from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal

import pytest

from src.controllers.management_report_controller import ManagementReportController
from src.controllers.report_filter_dto import ReportFilterDTO
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
from src.data_access.repositories.reporting_repository import InMemoryReportingRepository
from src.data_access.repositories.virtual_brand_repository import InMemoryVirtualBrandRepository
from src.domain.entities.cart_item import CartItem
from src.domain.entities.cod_reconciliation_report import CodReconciliationReport
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AddressType
from src.domain.entities.hub import Hub
from src.domain.entities.order_aggregate import Order
from src.domain.entities.order_enums import OrderState, PaymentMethod, PaymentState
from src.domain.entities.payment_transaction import PaymentTransaction
from src.domain.entities.report_enums import ReconciliationStatus, ReportGenerationState
from src.domain.entities.virtual_brand import VirtualBrand
from src.domain.services.report_analytics_service import ReportAnalyticsService


def _make_order(
    hub_id: str,
    items: list[CartItem],
    payment_method: PaymentMethod,
    payment_state: PaymentState,
    created_at: datetime,
    delivery_fee: Decimal = Decimal("25000"),
    voucher_discount: Decimal = Decimal("0"),
    final_state: OrderState = OrderState.PLACED,
) -> Order:
    order = Order(
        customer_id="CUST-001",
        hub_id=hub_id,
        address=CustomerAddress("123 Le Loi", "District 1", AddressType.HOME),
        distance_km=Decimal("2.5"),
        created_at=created_at,
    )
    for item in items:
        order.add_item(item)
    order.delivery_fee = delivery_fee
    order.voucher_discount = voucher_discount
    if final_state in {OrderState.BUILDING_CART, OrderState.PRICED, OrderState.AWAITING_PAYMENT}:
        order.state = final_state
        return order

    initial_pay_state = (
        PaymentState.COD_PENDING if payment_method == PaymentMethod.COD else PaymentState.AUTHORIZED
    )
    order.attach_payment(
        PaymentTransaction(
            order_id=order.order_id,
            method=payment_method,
            amount=order.grand_total(),
            state=initial_pay_state,
        )
    )
    order.mark_placed()
    order.payment.state = payment_state
    order.state = final_state
    return order


@pytest.fixture
def seeded_repos():
    hub_repo = InMemoryHubRepository()
    brand_repo = InMemoryVirtualBrandRepository()
    order_repo = InMemoryOrderRepository()

    hub_repo.save(Hub("HUB-001", "D1 Central Hub", "District 1", 10.7769, 106.7009, 30, 27))
    hub_repo.save(Hub("HUB-002", "D7 South Hub", "District 7", 10.7340, 106.7218, 25, 5))

    brand_repo.save(
        VirtualBrand(
            brand_id="BR-001",
            brand_name="Phở Chợ Lớn",
            assigned_hub_id="HUB-001",
            cuisine_type="Pho",
        )
    )
    brand_repo.save(
        VirtualBrand(
            brand_id="BR-002",
            brand_name="Bánh Mì Giòn Saigon",
            assigned_hub_id="HUB-001",
            cuisine_type="Street Food",
        )
    )
    brand_repo.save(
        VirtualBrand(
            brand_id="BR-003",
            brand_name="Cơm Tấm Đêm",
            assigned_hub_id="HUB-002",
            cuisine_type="Rice",
        )
    )

    # Order 1: HUB-001, COD collected, 2 brands, Nov 10
    order_repo.save(
        _make_order(
            hub_id="HUB-001",
            items=[
                CartItem("MI-001", "BR-001", "Phở Bò Đặc Biệt", Decimal("75000"), 2),
                CartItem("MI-002", "BR-002", "Bánh Mì Thịt Nướng", Decimal("45000"), 1),
            ],
            payment_method=PaymentMethod.COD,
            payment_state=PaymentState.COD_COLLECTED,
            created_at=datetime(2026, 11, 10, 12, 0, tzinfo=timezone.utc),
            delivery_fee=Decimal("27500"),
            voucher_discount=Decimal("10000"),
            final_state=OrderState.DELIVERED,
        )
    )

    # Order 2: HUB-001, Domestic gateway paid, Nov 15
    order_repo.save(
        _make_order(
            hub_id="HUB-001",
            items=[CartItem("MI-001", "BR-001", "Phở Bò Đặc Biệt", Decimal("75000"), 1)],
            payment_method=PaymentMethod.DOMESTIC_GATEWAY,
            payment_state=PaymentState.AUTHORIZED,
            created_at=datetime(2026, 11, 15, 18, 30, tzinfo=timezone.utc),
            delivery_fee=Decimal("20000"),
            final_state=OrderState.DELIVERED,
        )
    )

    # Order 3: HUB-001, Cancelled COD order (should count in cancellation rate, excluded from revenue & COD)
    order_repo.save(
        _make_order(
            hub_id="HUB-001",
            items=[CartItem("MI-002", "BR-002", "Bánh Mì Thịt Nướng", Decimal("45000"), 2)],
            payment_method=PaymentMethod.COD,
            payment_state=PaymentState.COD_PENDING,
            created_at=datetime(2026, 11, 16, 9, 0, tzinfo=timezone.utc),
            delivery_fee=Decimal("20000"),
            final_state=OrderState.CANCELLED,
        )
    )

    # Order 4: HUB-002, COD collected, Nov 20
    order_repo.save(
        _make_order(
            hub_id="HUB-002",
            items=[CartItem("MI-004", "BR-003", "Cơm Tấm Sườn", Decimal("65000"), 2)],
            payment_method=PaymentMethod.COD,
            payment_state=PaymentState.COD_COLLECTED,
            created_at=datetime(2026, 11, 20, 13, 0, tzinfo=timezone.utc),
            delivery_fee=Decimal("20000"),
            final_state=OrderState.DELIVERED,
        )
    )

    # Order 5: Incomplete draft (BUILDING_CART) — must be excluded from all reports
    order_repo.save(
        _make_order(
            hub_id="HUB-001",
            items=[CartItem("MI-001", "BR-001", "Phở Bò Đặc Biệt", Decimal("75000"), 5)],
            payment_method=PaymentMethod.COD,
            payment_state=PaymentState.PENDING,
            created_at=datetime(2026, 11, 21, 10, 0, tzinfo=timezone.utc),
            final_state=OrderState.BUILDING_CART,
        )
    )

    return InMemoryReportingRepository(
        order_repository=order_repo,
        hub_repository=hub_repo,
        brand_repository=brand_repo,
    )


@pytest.fixture
def service(seeded_repos):
    return ReportAnalyticsService(seeded_repos)


@pytest.fixture
def controller(service):
    return ManagementReportController(service)


def test_generate_sales_report_aggregates_platform_revenue_and_brand_labels(controller):
    report = controller.generate_sales_report()

    # 4 submitted orders (excludes BUILDING_CART): 3 delivered, 1 cancelled
    assert report.total_orders == 4
    assert report.fulfilled_or_placed_orders == 3
    assert report.cancelled_or_failed_orders == 1
    assert report.gross_food_subtotal == Decimal("400000.00")  # 195k + 75k + 130k
    assert report.total_delivery_fees == Decimal("67500.00")  # 27.5k + 20k + 20k
    assert report.total_voucher_discounts == Decimal("10000.00")
    assert report.net_revenue == Decimal("457500.00")
    assert report.revenue_by_brand["Phở Chợ Lớn"] == Decimal("225000.00")
    assert report.revenue_by_brand["Bánh Mì Giòn Saigon"] == Decimal("45000.00")
    assert report.revenue_by_brand["Cơm Tấm Đêm"] == Decimal("130000.00")
    assert report.quantity_by_item["Phở Bò Đặc Biệt"] == 3
    assert report.state == ReportGenerationState.REPORT_RENDERED


def test_sales_report_excludes_draft_orders(controller):
    report = controller.generate_sales_report(ReportFilterDTO(hub_id="HUB-001"))
    assert report.total_orders == 3  # Orders 1, 2, 3 only (Order 5 BUILDING_CART ignored)
    assert report.quantity_by_item["Phở Bò Đặc Biệt"] == 3


def test_sales_report_tracks_cancelled_and_failed_rate(controller):
    report = controller.generate_sales_report()
    assert report.cancellation_rate_percent() == Decimal("25.00")  # 1 / 4 = 25%


def test_sales_report_filters_by_hub_and_brand(controller):
    report = controller.generate_sales_report(
        ReportFilterDTO(hub_id="HUB-001", brand_id="BR-001")
    )
    assert report.total_orders == 2
    assert report.fulfilled_or_placed_orders == 2
    assert report.net_revenue == Decimal("225000.00")
    assert list(report.revenue_by_brand.keys()) == ["Phở Chợ Lớn"]


def test_sales_report_filters_by_date_range(controller):
    report = controller.generate_sales_report(
        ReportFilterDTO(
            start_date=datetime(2026, 11, 14, 0, 0, tzinfo=timezone.utc),
            end_date=datetime(2026, 11, 18, 23, 59, tzinfo=timezone.utc),
        )
    )
    # Matches Order 2 (delivered) + Order 3 (cancelled)
    assert report.total_orders == 2
    assert report.fulfilled_or_placed_orders == 1
    assert report.cancelled_or_failed_orders == 1
    assert report.net_revenue == Decimal("95000.00")


def test_sales_report_rejects_inverted_date_range(controller):
    with pytest.raises(ValueError, match="Start date cannot be later than end date"):
        controller.generate_sales_report(
            ReportFilterDTO(
                start_date=datetime(2026, 11, 25, tzinfo=timezone.utc),
                end_date=datetime(2026, 11, 10, tzinfo=timezone.utc),
            )
        )


def test_sales_report_rejects_unknown_hub(controller):
    with pytest.raises(ValueError, match="Hub 'HUB-404' not found"):
        controller.generate_sales_report(ReportFilterDTO(hub_id="HUB-404"))


def test_sales_report_empty_period_returns_zero_cancellation_rate(controller):
    report = controller.generate_sales_report(
        ReportFilterDTO(
            start_date=datetime(2025, 1, 1, tzinfo=timezone.utc),
            end_date=datetime(2025, 1, 2, tzinfo=timezone.utc),
        )
    )
    assert report.total_orders == 0
    assert report.net_revenue == Decimal("0.00")
    assert report.cancellation_rate_percent() == Decimal("0.00")


def test_generate_hub_utilization_report_all_hubs_and_busy_threshold(controller):
    reports = controller.generate_hub_utilization_report()
    by_id = {r.hub_id: r for r in reports}

    assert by_id["HUB-001"].utilization_percent == Decimal("90.00")
    assert by_id["HUB-001"].is_busy is True
    assert by_id["HUB-001"].period_order_count == 3  # excludes BUILDING_CART

    assert by_id["HUB-002"].utilization_percent == Decimal("20.00")
    assert by_id["HUB-002"].is_busy is False
    assert by_id["HUB-002"].period_order_count == 1


def test_hub_utilization_report_filters_single_hub_and_period_order_count(controller):
    reports = controller.generate_hub_utilization_report(
        ReportFilterDTO(
            hub_id="HUB-002",
            start_date=datetime(2026, 11, 19, tzinfo=timezone.utc),
            end_date=datetime(2026, 11, 21, tzinfo=timezone.utc),
        )
    )
    assert len(reports) == 1
    assert reports[0].hub_id == "HUB-002"
    assert reports[0].period_order_count == 1


def test_hub_utilization_report_rejects_unknown_hub(controller):
    with pytest.raises(ValueError, match="Hub 'HUB-UNKNOWN' not found"):
        controller.generate_hub_utilization_report(ReportFilterDTO(hub_id="HUB-UNKNOWN"))


def test_cod_reconciliation_reconciled_when_remitted_matches_collected(controller):
    # HUB-001 Order 1 COD grand total = 195000 + 27500 - 10000 = 212500
    report = controller.generate_cod_reconciliation_report(
        ReportFilterDTO(hub_id="HUB-001", remitted_cash_amount=Decimal("212500"))
    )
    assert report.total_cod_orders == 1
    assert report.expected_cod_amount == Decimal("212500.00")
    assert report.collected_cod_amount == Decimal("212500.00")
    assert report.remitted_cash_amount == Decimal("212500.00")
    assert report.variance_amount == Decimal("0.00")
    assert report.status == ReconciliationStatus.RECONCILED


def test_cod_reconciliation_detects_shortage_variance(controller):
    report = controller.generate_cod_reconciliation_report(
        ReportFilterDTO(hub_id="HUB-001", remitted_cash_amount=Decimal("200000"))
    )
    assert report.variance_amount == Decimal("12500.00")
    assert report.status == ReconciliationStatus.VARIANCE_DETECTED


def test_cod_reconciliation_no_cod_transactions_status(controller):
    report = controller.generate_cod_reconciliation_report(
        ReportFilterDTO(
            hub_id="HUB-001",
            start_date=datetime(2026, 11, 14, tzinfo=timezone.utc),
            end_date=datetime(2026, 11, 18, tzinfo=timezone.utc),
        )
    )
    # Only Order 2 (DOMESTIC_GATEWAY) and Order 3 (CANCELLED COD) fall in this range
    assert report.total_cod_orders == 0
    assert report.expected_cod_amount == Decimal("0.00")
    assert report.status == ReconciliationStatus.NO_COD_TRANSACTIONS


def test_cod_reconciliation_excludes_cancelled_and_gateway_orders(controller):
    report = controller.generate_cod_reconciliation_report()
    # Order 1 (212500) + Order 4 (150000) = 362500
    assert report.total_cod_orders == 2
    assert report.expected_cod_amount == Decimal("362500.00")
    assert report.collected_cod_amount == Decimal("362500.00")
    assert report.status == ReconciliationStatus.RECONCILED


def test_cod_reconciliation_rejects_negative_remitted_cash(controller):
    with pytest.raises(ValueError, match="cannot be negative"):
        controller.generate_cod_reconciliation_report(
            ReportFilterDTO(hub_id="HUB-001", remitted_cash_amount=Decimal("-5000"))
        )


def test_run_daily_cutoff_audit_locks_and_persists_immutable_snapshot(controller):
    snapshot = controller.run_daily_cutoff_audit(
        ReportFilterDTO(hub_id="HUB-001", remitted_cash_amount=Decimal("212500"))
    )
    assert snapshot.is_locked_in_ledger is True
    assert snapshot.state == ReportGenerationState.ARCHIVED_LEDGER
    assert snapshot.archived_at is not None
    assert snapshot.status == ReconciliationStatus.RECONCILED

    archived = controller.list_archived_ledgers(hub_id="HUB-001")
    assert len(archived) == 1
    assert archived[0].snapshot_id == snapshot.snapshot_id


def test_list_archived_ledgers_filters_by_hub(controller):
    controller.run_daily_cutoff_audit(
        ReportFilterDTO(hub_id="HUB-001", remitted_cash_amount=Decimal("212500"))
    )
    controller.run_daily_cutoff_audit(
        ReportFilterDTO(hub_id="HUB-002", remitted_cash_amount=Decimal("150000"))
    )
    assert len(controller.list_archived_ledgers()) == 2
    assert len(controller.list_archived_ledgers(hub_id="HUB-001")) == 1
    assert len(controller.list_archived_ledgers(hub_id="HUB-002")) == 1


def test_cod_reconciliation_snapshot_cannot_be_locked_twice():
    report = CodReconciliationReport(hub_id="HUB-001")
    report.lock_daily_cutoff()
    with pytest.raises(ValueError, match="already locked"):
        report.lock_daily_cutoff()
