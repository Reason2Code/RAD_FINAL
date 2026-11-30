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
        self._jobs_container = None

    def build(self) -> None:
        with ui.card().classes("w-full max-w-2xl mx-auto p-4"):
            with ui.row().classes("w-full items-center justify-between"):
                ui.label(f"SaigonBite Shipper App — {self.shipper_id}").classes(
                    "text-xl font-bold"
                )
                ui.button("Refresh", on_click=self._refresh_all).props("outline")

            self._balance_label = ui.label(self._balance_text()).classes(
                "text-base font-medium text-orange-700"
            )

            ui.separator().classes("my-2")
            ui.label("Active Dispatch Offers & Deliveries").classes("text-lg font-semibold")
            self._jobs_container = ui.column().classes("w-full gap-3 mt-1")
            self._render_jobs()

            ui.separator().classes("my-3")
            ui.label("Shift Cash Ledger & Reconciliation").classes("text-lg font-semibold")
            with ui.row().classes("w-full items-end gap-2"):
                deposit_input = ui.number("Shift Cash Deposit (VND)", value=0).classes("flex-1")
                ui.button(
                    "Reconcile Shift Cash",
                    on_click=lambda: self._reconcile(float(deposit_input.value or 0)),
                )
                ui.button(
                    "End Shift Check",
                    on_click=self._end_shift_check,
                ).props("outline color=warning")

    def _balance_text(self) -> str:
        try:
            bal = self.controller.get_cash_balance(self.shipper_id)
            return f"Unremitted COD Cash: {bal:,.0f} VND (Cap: 500,000 VND/order)"
        except ValueError:
            return "Unremitted COD Cash: 0 VND"

    def _refresh_all(self) -> None:
        if self._balance_label is not None:
            self._balance_label.set_text(self._balance_text())
        self._render_jobs()

    def _render_jobs(self) -> None:
        if self._jobs_container is None:
            return
        self._jobs_container.clear()
        assignments = self.controller.list_assignments()
        with self._jobs_container:
            if not assignments:
                ui.label("No dispatch offers yet. Stage an order in Kitchen KDS first.").classes(
                    "text-gray-500"
                )
                return
            for job in assignments:
                with ui.card().classes("w-full p-3"):
                    ui.label(
                        f"[{job.assignment_id}] Order {job.order_id} — Status: {job.status} "
                        f"| COD: {job.cod_amount_vnd:,.0f} VND"
                    ).classes("font-medium")
                    ui.label(f"Expected Rack QR: {job.expected_qr_code}").classes(
                        "text-xs text-gray-600"
                    )

                    if job.status == "PENDING_DISPATCH":
                        ui.button(
                            "Accept Dispatch",
                            on_click=lambda aid=job.assignment_id: self._accept(aid),
                        ).classes("mt-2")
                    elif job.status == "ASSIGNED":
                        qr_in = ui.input("Scanned Rack QR Code", value=job.expected_qr_code).classes(
                            "w-full"
                        )
                        ui.button(
                            "Accept & Scan QR Pickup",
                            on_click=lambda aid=job.assignment_id, q=qr_in: self._pickup(
                                aid, q.value
                            ),
                        ).classes("mt-1")
                    elif job.status == "IN_TRANSIT":
                        proof_in = ui.input("Proof of Delivery (OTP/Signature)", value="OTP-4821")
                        cod_in = ui.number("COD Collected (VND)", value=job.cod_amount_vnd)
                        with ui.row().classes("gap-2 mt-1"):
                            ui.button(
                                "Confirm Drop-off",
                                on_click=lambda aid=job.assignment_id, p=proof_in, c=cod_in: self._dropoff(
                                    aid, p.value, float(c.value or 0)
                                ),
                            ).props("color=positive")
                            ui.button(
                                f"Log Failed Attempt ({job.failed_attempts}/3)",
                                on_click=lambda aid=job.assignment_id: self._log_failure(
                                    aid, "Customer unreachable"
                                ),
                            ).props("outline color=negative")

    def _accept(self, assignment_id: str) -> None:
        try:
            self.controller.accept_dispatch(assignment_id, self.shipper_id)
            ui.notify(f"Accepted dispatch {assignment_id}", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _pickup(self, assignment_id: str, scanned_qr: str) -> None:
        try:
            dto = self.controller.confirm_pickup(assignment_id, self.shipper_id, scanned_qr)
            ui.notify(f"QR verified — Order {dto.order_id[:8]} IN_TRANSIT", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _dropoff(self, assignment_id: str, proof: str, cod_vnd: float) -> None:
        try:
            dto = self.controller.confirm_dropoff(assignment_id, proof, cod_vnd)
            ui.notify(f"Order {dto.order_id[:8]} DELIVERED", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _log_failure(self, assignment_id: str, reason: str) -> None:
        try:
            dto = self.controller.report_failure(assignment_id, reason)
            ui.notify(
                f"Attempt {dto.failed_attempts}/3 logged (Status: {dto.status})",
                type="warning",
            )
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _reconcile(self, deposited_vnd: float) -> None:
        try:
            receipt = self.controller.reconcile_shift_cash(self.shipper_id, deposited_vnd)
            ui.notify(f"Shift reconciled — Receipt {receipt.receipt_code}", type="positive")
            self._refresh_all()
        except ValueError as exc:
            ui.notify(str(exc), type="negative")

    def _end_shift_check(self) -> None:
        locked = self.controller.end_shift_check(self.shipper_id)
        if locked:
            ui.notify("Shift locked: remit unremitted COD cash before next shift", type="warning")
        else:
            ui.notify("Shift clear: 0 VND unremitted cash", type="positive")
