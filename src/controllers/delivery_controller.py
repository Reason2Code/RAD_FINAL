"""Shipper delivery and COD controller for UC #10 (author: 524H0023)."""
from __future__ import annotations

from decimal import Decimal

from ..domain.entities.cash_ledger_entry import CashLedgerEntry
from ..domain.entities.delivery_assignment import DeliveryAssignment
from ..domain.services.cash_ledger_service import CashLedgerService
from ..domain.services.delivery_service import DeliveryDispatchService
from .dispatch_offer_dto import DispatchOfferDTO


class ShipperDeliveryController:
    """Use-case facade for UC #10: Deliver an Order (Pickup, Transit, COD, Failure)."""

    def __init__(
        self,
        dispatch_service: DeliveryDispatchService,
        cash_ledger_service: CashLedgerService,
    ):
        self.dispatch_service = dispatch_service
        self.cash_ledger_service = cash_ledger_service

    def _to_dto(self, assignment: DeliveryAssignment) -> DispatchOfferDTO:
        return DispatchOfferDTO(
            assignment_id=assignment.assignment_id,
            order_id=assignment.order_id,
            hub_id=assignment.hub_id,
            expected_qr_code=assignment.expected_qr_code,
            cod_amount_vnd=float(assignment.cod_amount),
            status=assignment.status.value,
            shipper_id=assignment.shipper_id,
            failed_attempts=assignment.failed_contact_attempts,
        )

    def list_assignments(self) -> list[DispatchOfferDTO]:
        return [self._to_dto(a) for a in self.dispatch_service.repos.deliveries.list_assignments()]

    def create_dispatch_offer(self, order_id: str) -> DispatchOfferDTO:
        assignment = self.dispatch_service.create_dispatch_offer(order_id)
        return self._to_dto(assignment)

    def auto_assign_nearest_shipper(self, assignment_id: str, hub_id: str) -> DispatchOfferDTO:
        nearest = self.dispatch_service.find_nearest_shipper(hub_id)
        assignment = self.dispatch_service.accept_dispatch(assignment_id, nearest.shipper_id)
        return self._to_dto(assignment)

    def accept_dispatch(self, assignment_id: str, shipper_id: str) -> DispatchOfferDTO:
        assignment = self.dispatch_service.accept_dispatch(assignment_id, shipper_id)
        return self._to_dto(assignment)

    def confirm_pickup(
        self, assignment_id: str, shipper_id: str, scanned_qr: str
    ) -> DispatchOfferDTO:
        assignment = self.dispatch_service.confirm_hub_pickup(assignment_id, shipper_id, scanned_qr)
        return self._to_dto(assignment)

    def update_gps(
        self, assignment_id: str, latitude: float, longitude: float
    ) -> DispatchOfferDTO:
        assignment = self.dispatch_service.update_transit_location(assignment_id, latitude, longitude)
        return self._to_dto(assignment)

    def confirm_dropoff(
        self,
        assignment_id: str,
        proof_of_delivery: str,
        cash_collected_vnd: float = 0.0,
    ) -> DispatchOfferDTO:
        assignment = self.dispatch_service.confirm_delivery_dropoff(
            assignment_id, proof_of_delivery, Decimal(str(cash_collected_vnd))
        )
        return self._to_dto(assignment)

    def report_failure(self, assignment_id: str, reason: str) -> DispatchOfferDTO:
        assignment = self.dispatch_service.report_delivery_failure(assignment_id, reason)
        return self._to_dto(assignment)

    def get_cash_balance(self, shipper_id: str) -> float:
        return float(self.cash_ledger_service.get_unremitted_balance(shipper_id))

    def end_shift_check(self, shipper_id: str) -> bool:
        return self.cash_ledger_service.lock_shift_if_unremitted(shipper_id)

    def reconcile_shift_cash(self, shipper_id: str, deposited_vnd: float) -> CashLedgerEntry:
        return self.cash_ledger_service.reconcile_shift_cash(
            shipper_id, Decimal(str(deposited_vnd))
        )
