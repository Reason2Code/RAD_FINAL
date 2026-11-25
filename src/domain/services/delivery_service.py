"""Delivery dispatch and custody service for UC #10 (author: 524H0023)."""
from __future__ import annotations

from decimal import Decimal
import math

from ...data_access.repositories.repository_bundle import RepositoryBundle
from ..entities.delivery_assignment import DeliveryAssignment
from ..entities.money import money
from ..entities.order_enums import OrderState, PaymentMethod
from ..entities.shipper import Shipper
from .cash_ledger_service import CashLedgerService


class DeliveryDispatchService:
    """Handles proximity dispatch, QR rack custody handoff, drop-off, and failure fallbacks."""

    def __init__(self, repositories: RepositoryBundle, cash_ledger: CashLedgerService):
        self.repos = repositories
        self.cash_ledger = cash_ledger

    def create_dispatch_offer(self, order_id: str) -> DeliveryAssignment:
        order = self.repos.orders.find_by_id(order_id)
        kitchen_order = self.repos.kitchen.find_kitchen_order(order_id)
        if order is None or kitchen_order is None:
            raise ValueError(f"Order {order_id} not found")
        if order.state is not OrderState.READY_FOR_PICKUP or not kitchen_order.qr_code:
            raise ValueError("Order must be READY_FOR_PICKUP with a rack QR code before dispatch")

        cod_amount = (
            order.grand_total()
            if (order.payment and order.payment.method is PaymentMethod.COD)
            else money(0)
        )
        assignment = DeliveryAssignment(
            order_id=order.order_id,
            hub_id=order.hub_id,
            expected_qr_code=kitchen_order.qr_code,
            cod_amount=cod_amount,
        )
        self.repos.deliveries.save_assignment(assignment)
        return assignment

    def find_nearest_shipper(self, hub_id: str) -> Shipper:
        hub = self.repos.hubs.find_by_id(hub_id)
        if hub is None:
            raise ValueError(f"Hub {hub_id} not found")
        candidates = self.repos.deliveries.list_available_shippers()
        if not candidates:
            raise ValueError("No available shippers found near hub")

        return min(
            candidates,
            key=lambda s: math.hypot(s.latitude - hub.latitude, s.longitude - hub.longitude),
        )

    def accept_dispatch(self, assignment_id: str, shipper_id: str) -> DeliveryAssignment:
        assignment = self.repos.deliveries.find_assignment(assignment_id)
        shipper = self.repos.deliveries.find_shipper(shipper_id)
        if assignment is None or shipper is None:
            raise ValueError("Delivery assignment or shipper not found")
        if not shipper.can_accept_job():
            raise ValueError(f"Shipper {shipper_id} is unavailable or locked for cash reconciliation")

        assignment.assign_shipper(shipper_id)
        shipper.is_available = False
        self.repos.deliveries.save_assignment(assignment)
        self.repos.deliveries.save_shipper(shipper)
        return assignment

    def confirm_hub_pickup(
        self, assignment_id: str, shipper_id: str, scanned_qr: str
    ) -> DeliveryAssignment:
        assignment = self.repos.deliveries.find_assignment(assignment_id)
        if assignment is None:
            raise ValueError(f"Assignment {assignment_id} not found")
        order = self.repos.orders.find_by_id(assignment.order_id)
        if order is None:
            raise ValueError(f"Order {assignment.order_id} not found")

        assignment.confirm_pickup(shipper_id, scanned_qr)
        order.mark_in_transit()
        self.repos.orders.save(order)
        self.repos.deliveries.save_assignment(assignment)
        return assignment

    def update_transit_location(
        self, assignment_id: str, latitude: float, longitude: float
    ) -> DeliveryAssignment:
        assignment = self.repos.deliveries.find_assignment(assignment_id)
        if assignment is None:
            raise ValueError(f"Assignment {assignment_id} not found")
        assignment.update_location(latitude, longitude)
        self.repos.deliveries.save_assignment(assignment)
        return assignment

    def confirm_delivery_dropoff(
        self,
        assignment_id: str,
        proof_of_delivery: str,
        cash_collected: Decimal = Decimal("0"),
    ) -> DeliveryAssignment:
        assignment = self.repos.deliveries.find_assignment(assignment_id)
        if assignment is None:
            raise ValueError(f"Assignment {assignment_id} not found")
        order = self.repos.orders.find_by_id(assignment.order_id)
        if order is None:
            raise ValueError(f"Order {assignment.order_id} not found")

        if assignment.cod_amount > money(0):
            if money(cash_collected) != assignment.cod_amount:
                raise ValueError(
                    f"Collected cash ({money(cash_collected)}) must equal COD due ({assignment.cod_amount})"
                )
            assert assignment.shipper_id is not None
            self.cash_ledger.record_cod_collection(
                assignment.shipper_id, assignment.order_id, assignment.cod_amount
            )

        assignment.confirm_delivered(proof_of_delivery)
        order.mark_delivered()
        self.repos.orders.save(order)
        self.repos.deliveries.save_assignment(assignment)

        if assignment.shipper_id:
            shipper = self.repos.deliveries.find_shipper(assignment.shipper_id)
            if shipper:
                shipper.is_available = True
                self.repos.deliveries.save_shipper(shipper)
        return assignment

    def report_delivery_failure(self, assignment_id: str, reason: str) -> DeliveryAssignment:
        assignment = self.repos.deliveries.find_assignment(assignment_id)
        if assignment is None:
            raise ValueError(f"Assignment {assignment_id} not found")
        order = self.repos.orders.find_by_id(assignment.order_id)
        if order is None:
            raise ValueError(f"Order {assignment.order_id} not found")

        reached_limit = assignment.record_failed_attempt(reason)
        if reached_limit:
            order.mark_failed_delivery()
            self.repos.orders.save(order)
            if assignment.shipper_id:
                shipper = self.repos.deliveries.find_shipper(assignment.shipper_id)
                if shipper:
                    shipper.is_available = True
                    self.repos.deliveries.save_shipper(shipper)
        self.repos.deliveries.save_assignment(assignment)
        return assignment
