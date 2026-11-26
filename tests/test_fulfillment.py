"""Post-condition automated test suite for UC #8 & UC #10 (author: 524H0023)."""
from __future__ import annotations

from decimal import Decimal
import unittest

from src.controllers.delivery_controller import ShipperDeliveryController
from src.controllers.kitchen_controller import KitchenOrderController
from src.data_access.repositories.customer_repository import InMemoryCustomerRepository
from src.data_access.repositories.hub_repository import InMemoryHubRepository
from src.data_access.repositories.menu_repository import InMemoryMenuRepository
from src.data_access.repositories.order_repository import InMemoryOrderRepository
from src.data_access.repositories.repository_bundle import RepositoryBundle
from src.data_access.repositories.voucher_repository import InMemoryVoucherRepository
from src.domain.entities.cart_item import CartItem
from src.domain.entities.customer_address import CustomerAddress
from src.domain.entities.customer_enums import AddressType
from src.domain.entities.fulfillment_enums import DeliveryStatus, KitchenStation, TicketState
from src.domain.entities.hub import Hub
from src.domain.entities.order_aggregate import Order
from src.domain.entities.order_enums import OrderState, PaymentMethod, PaymentState
from src.domain.entities.payment_transaction import PaymentTransaction
from src.domain.entities.shipper import Shipper
from src.domain.services.cash_ledger_service import CashLedgerService
from src.domain.services.delivery_service import DeliveryDispatchService
from src.domain.services.kitchen_service import KitchenFulfillmentService


class TestFulfillmentPostConditions(unittest.TestCase):
    """Verifies Section 2.2 post-conditions for UC #8 (KDS) and UC #10 (Delivery/COD)."""

    def setUp(self) -> None:
        self.repos = RepositoryBundle(
            customers=InMemoryCustomerRepository(),
            hubs=InMemoryHubRepository(),
            menu_items=InMemoryMenuRepository(),
            orders=InMemoryOrderRepository(),
            vouchers=InMemoryVoucherRepository(),
        )
        self.repos.hubs.save(
            Hub("HUB-001", "District 1 Hub", "District 1", 10.7769, 106.7009, capacity=30, active_orders=10)
        )
        self.repos.deliveries.save_shipper(
            Shipper("SHP-001", "Le Minh Tuan", "0909888777", "59X3-123.45", 10.7775, 106.7012)
        )
        self.repos.deliveries.save_shipper(
            Shipper("SHP-002", "Tran Hoang Nam", "0912333444", "59D2-987.65", 10.7900, 106.6800)
        )

        self.kitchen_service = KitchenFulfillmentService(self.repos)
        self.cash_service = CashLedgerService(self.repos)
        self.dispatch_service = DeliveryDispatchService(self.repos, self.cash_service)

        self.kitchen_ctrl = KitchenOrderController(self.kitchen_service)
        self.delivery_ctrl = ShipperDeliveryController(self.dispatch_service, self.cash_service)

    def _create_placed_order(
        self, payment_method: PaymentMethod = PaymentMethod.COD, item_price: Decimal = Decimal("75000")
    ) -> Order:
        order = Order(
            customer_id="CUST-001",
            hub_id="HUB-001",
            address=CustomerAddress("123 Le Loi", "District 1", AddressType.HOME),
            distance_km=Decimal("2.0"),
        )
        order.add_item(CartItem("MI-001", "BR-001", "Pho Bo Dac Biet", item_price, 2))
        order.add_item(CartItem("MI-002", "BR-002", "Banh Mi Thit Nuong", Decimal("45000"), 1))
        pay_state = (
            PaymentState.COD_PENDING
            if payment_method is PaymentMethod.COD
            else PaymentState.AUTHORIZED
        )
        order.attach_payment(
            PaymentTransaction(
                order_id=order.order_id,
                method=payment_method,
                amount=order.grand_total(),
                state=pay_state,
            )
        )
        order.mark_placed()
        self.repos.orders.save(order)
        return order

    # TC-04 (UC #8): Station tickets complete -> Order transitions CONFIRMED -> PREPARING -> READY_FOR_PICKUP
    def test_kds_state_transitions(self) -> None:
        order = self._create_placed_order()
        kitchen_order = self.kitchen_ctrl.ingest_order(order.order_id)

        self.assertEqual(order.state, OrderState.CONFIRMED)
        self.assertEqual(len(kitchen_order.tickets), 2)

        broth_queue = self.kitchen_ctrl.get_station_queue("HUB-001", KitchenStation.BROTH)
        grill_queue = self.kitchen_ctrl.get_station_queue("HUB-001", KitchenStation.GRILL)
        self.assertEqual(len(broth_queue), 1)
        self.assertEqual(len(grill_queue), 1)

        # Cook claims and finishes all tickets
        for ticket in kitchen_order.tickets:
            self.kitchen_ctrl.start_item_prep(ticket.ticket_id, cook_id="COOK-01")
            self.assertEqual(order.state, OrderState.PREPARING)
            self.kitchen_ctrl.complete_item_prep(ticket.ticket_id)

        staged = self.kitchen_ctrl.mark_order_ready(order.order_id, rack_slot="RACK-A1")
        self.assertEqual(order.state, OrderState.READY_FOR_PICKUP)
        self.assertEqual(staged.rack_slot, "RACK-A1")
        self.assertIsNotNone(staged.qr_code)
        self.assertTrue(all(t.state is TicketState.ARCHIVED for t in staged.tickets))

    # TC-05 (UC #8): Hub load >= 90% triggers busy-kitchen throttling
    def test_hub_capacity_throttling(self) -> None:
        hub = self.repos.hubs.find_by_id("HUB-001")
        assert hub is not None
        hub.active_orders = 27  # 27 / 30 = 90% BUSY threshold
        self.repos.hubs.save(hub)

        order = self._create_placed_order()
        with self.assertRaisesRegex(ValueError, "BUSY"):
            self.kitchen_ctrl.ingest_order(order.order_id)

    # TC-06 (UC #8): Kitchen staff 86-ing toggles item unavailable immediately
    def test_kitchen_stockout_toggle(self) -> None:
        self.assertTrue(self.repos.menu_items.is_available("MI-001"))
        still_available = self.kitchen_ctrl.toggle_item_stockout("MI-001")
        self.assertFalse(still_available)
        self.assertFalse(self.repos.menu_items.is_available("MI-001"))

    # TC-07 (UC #10): Shipper scans rack QR -> custody transferred, status IN_TRANSIT
    def test_shipper_qr_custody_transfer(self) -> None:
        order = self._create_placed_order()
        kitchen_order = self.kitchen_ctrl.ingest_order(order.order_id)
        for ticket in kitchen_order.tickets:
            self.kitchen_ctrl.start_item_prep(ticket.ticket_id, "COOK-01")
            self.kitchen_ctrl.complete_item_prep(ticket.ticket_id)
        staged = self.kitchen_ctrl.mark_order_ready(order.order_id, "RACK-B2")
        assert staged.qr_code is not None

        offer = self.delivery_ctrl.create_dispatch_offer(order.order_id)
        assigned = self.delivery_ctrl.auto_assign_nearest_shipper(offer.assignment_id, "HUB-001")
        self.assertEqual(assigned.shipper_id, "SHP-001")

        # Wrong QR rejected
        with self.assertRaisesRegex(ValueError, "Invalid rack QR"):
            self.delivery_ctrl.confirm_pickup(assigned.assignment_id, "SHP-001", "WRONG-QR")

        # Valid QR transfers custody
        in_transit = self.delivery_ctrl.confirm_pickup(
            assigned.assignment_id, "SHP-001", staged.qr_code
        )
        self.assertEqual(in_transit.status, DeliveryStatus.IN_TRANSIT.value)
        self.assertEqual(order.state, OrderState.IN_TRANSIT)

    # TC-08 (UC #10): COD collected increments shift ledger; shift reconciliation zeroes balance
    def test_cod_shift_reconciliation(self) -> None:
        order = self._create_placed_order(PaymentMethod.COD)
        kitchen_order = self.kitchen_ctrl.ingest_order(order.order_id)
        for ticket in kitchen_order.tickets:
            self.kitchen_ctrl.start_item_prep(ticket.ticket_id, "COOK-01")
            self.kitchen_ctrl.complete_item_prep(ticket.ticket_id)
        staged = self.kitchen_ctrl.mark_order_ready(order.order_id, "RACK-C1")
        assert staged.qr_code is not None

        offer = self.delivery_ctrl.create_dispatch_offer(order.order_id)
        self.delivery_ctrl.accept_dispatch(offer.assignment_id, "SHP-001")
        self.delivery_ctrl.confirm_pickup(offer.assignment_id, "SHP-001", staged.qr_code)

        cod_due = float(order.grand_total())
        delivered = self.delivery_ctrl.confirm_dropoff(
            offer.assignment_id, proof_of_delivery="OTP-4821", cash_collected_vnd=cod_due
        )
        self.assertEqual(delivered.status, DeliveryStatus.DELIVERED.value)
        self.assertEqual(order.state, OrderState.DELIVERED)
        self.assertEqual(self.delivery_ctrl.get_cash_balance("SHP-001"), cod_due)

        receipt = self.delivery_ctrl.reconcile_shift_cash("SHP-001", cod_due)
        self.assertEqual(receipt.entry_type, "RECONCILIATION")
        self.assertEqual(self.delivery_ctrl.get_cash_balance("SHP-001"), 0.0)

    # TC-09 (UC #10): 3 failed contact attempts flag order as FAILED_DELIVERY
    def test_delivery_failure_fallback(self) -> None:
        order = self._create_placed_order(PaymentMethod.DOMESTIC_GATEWAY)
        kitchen_order = self.kitchen_ctrl.ingest_order(order.order_id)
        for ticket in kitchen_order.tickets:
            self.kitchen_ctrl.start_item_prep(ticket.ticket_id, "COOK-01")
            self.kitchen_ctrl.complete_item_prep(ticket.ticket_id)
        staged = self.kitchen_ctrl.mark_order_ready(order.order_id, "RACK-D1")
        assert staged.qr_code is not None

        offer = self.delivery_ctrl.create_dispatch_offer(order.order_id)
        self.delivery_ctrl.accept_dispatch(offer.assignment_id, "SHP-001")
        self.delivery_ctrl.confirm_pickup(offer.assignment_id, "SHP-001", staged.qr_code)

        r1 = self.delivery_ctrl.report_failure(offer.assignment_id, "No answer #1")
        r2 = self.delivery_ctrl.report_failure(offer.assignment_id, "No answer #2")
        self.assertEqual(r1.status, DeliveryStatus.IN_TRANSIT.value)
        self.assertEqual(r2.status, DeliveryStatus.IN_TRANSIT.value)

        r3 = self.delivery_ctrl.report_failure(offer.assignment_id, "No answer #3 (10-min timeout)")
        self.assertEqual(r3.status, DeliveryStatus.FAILED_DELIVERY.value)
        self.assertEqual(order.state, OrderState.FAILED_DELIVERY)


if __name__ == "__main__":
    unittest.main()
