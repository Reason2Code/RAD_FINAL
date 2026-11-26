"""NiceGUI mobile view for UC #10 Shipper Delivery & COD (author: 524H0023)."""
from __future__ import annotations

from nicegui import ui

from ..controllers.delivery_controller import ShipperDeliveryController


class ShipperDeliveryView:
    """Presentation class for Contract Shipper Mobile App using NiceGUI."""

    def __init__(self, controller: ShipperDeliveryController, shipper_id: str = "SHP-001"):
        self.controller = controller
        self.shipper_id = shipper_id
        self._balance_label = None

    def build(self) -> None:
        with ui.card().classes("w-full max-w-md mx-auto p-4"):
            ui.label(f"SaigonBite Shipper App — {self.shipper_id}").classes("text-xl font-bold")
            self._balance_label = ui.label(self._balance_text()).classes("text-sm text-gray-600")

            ui.separator().classes("my-2")
            assignment_input = ui.input("Assignment ID")
            qr_input = ui.input("Scanned Rack QR Code")
            ui.button(
                "Accept & Scan QR Pickup",
                on_click=lambda: self._pickup(assignment_input.value, qr_input.value),
            ).classes("w-full mt-2")

            ui.separator().classes("my-3")
            proof_input = ui.input("Proof of Delivery (Signature / OTP)", value="OTP-9921")
            cod_input = ui.number("COD Collected (VND)", value=0)
            ui.button(
                "Confirm Drop-off",
                on_click=lambda: self._dropoff(
                    assignment_input.value, proof_input.value, float(cod_input.value or 0)
                ),
            ).classes("w-full mt-2")

            reason_input = ui.input("Failure Reason", value="Customer unreachable")
            ui.button(
                "Log Failed Contact Attempt",
                on_click=lambda: self._log_failure(assignment_input.value, reason_input.value),
            ).classes("w-full mt-2")

            ui.separator().classes("my-3")
            deposit_input = ui.number("Shift Cash Deposit (VND)", value=0)
            ui.button(
                "Reconcile Shift Cash",
                on_click=lambda: self._reconcile(float(deposit_input.value or 0)),
            ).classes("w-full mt-2")

    def _balance_text(self) -> str:
        try:
            bal = self.controller.get_cash_balance(self.shipper_id)
            return f"Unremitted COD Cash: {bal:,.0f} VND"
        except ValueError:
            return "Unremitted COD Cash: 0 VND"

    def _refresh_balance(self) -> None:
        if self._balance_label is not None:
            self._balance_label.set_text(self._balance_text())

    def _pickup(self, assignment_id: str, scanned_qr: str) -> None:
        try:
            dto = self.controller.confirm_pickup(assignment_id, self.shipper_id, scanned_qr)
            ui.notify(f"Pickup verified — Order {dto.order_id[:8]} IN_TRANSIT", type="positive")
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _dropoff(self, assignment_id: str, proof: str, cod_vnd: float) -> None:
        try:
            dto = self.controller.confirm_dropoff(assignment_id, proof, cod_vnd)
            self._refresh_balance()
            ui.notify(f"Order {dto.order_id[:8]} DELIVERED", type="positive")
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _log_failure(self, assignment_id: str, reason: str) -> None:
        try:
            dto = self.controller.report_failure(assignment_id, reason)
            ui.notify(
                f"Attempt {dto.failed_attempts}/3 logged (Status: {dto.status})",
                type="warning",
            )
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _reconcile(self, deposited_vnd: float) -> None:
        try:
            receipt = self.controller.reconcile_shift_cash(self.shipper_id, deposited_vnd)
            self._refresh_balance()
            ui.notify(f"Shift reconciled — Receipt {receipt.receipt_code}", type="positive")
        except ValueError as exc:
            ui.notify(str(exc), type="negative")
