# Use Case #10: Deliver an Order (Shipper Dispatch & COD)

**Assigned Owner**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — SPRINT MASTER)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Video Presentation Topic**: Chosen by Member 2 for Part 3  
**Report Sections**: Section II (2.2.4) & Section III (3.4)

---

## Required Artifact Checklist for UC #10

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [ ] `01_description.md`: Fully Developed Use Case Description (Pre: READY_FOR_PICKUP; Post: DELIVERED / FAILED_DELIVERY, COD cash logged).
- [ ] `02_activity_diagram.puml` (and `.png`): Automated dispatch, rack QR custody verification, transit, drop-off cash collection, failed delivery fallback.
- [ ] `03_ssd.puml` (and `.png`): System Sequence Diagram with signatures:
  * `acceptDeliveryDispatch(dispatchId, shipperId): DispatchDTO`
  * `confirmHubPickup(orderId, qrCode): PickupStatusDTO`
  * `updateTransitLocation(orderId, lat, lng): boolean`
  * `confirmDeliveryDropoff(orderId, paymentMode, cashCollected, signature): ReceiptDTO`
  * `reportDeliveryFailure(orderId, reasonCode, photoUri): FailureReportDTO`
- [ ] `04_state_machine.puml` (and `.png`): `ShipperDeliveryState` (`READY_FOR_PICKUP` $\rightarrow$ `PICKED_UP_IN_TRANSIT` $\rightarrow$ `DELIVERED` $\rightarrow$ `COD_RECONCILED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [ ] `05_design_classes.md`: Tabulation of View (`ShipperMobileView`), Controller (`ShipperDeliveryController`), Domain (`DeliveryDispatchService`, `CashLedgerService`, `DeliveryAssignment`), Data Access (`IDeliveryRepository`, `SqlDeliveryRepository`).
- [ ] `06_crc_cards.md`: Class-Responsibility-Collaboration cards.
- [ ] `07_layered_dcd.puml` (and `.png`): 3-Layer Design Class Diagram.
- [ ] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram for `confirmDeliveryDropoff()`.
- [ ] `09_final_dcd.puml` (and `.png`): Final Design Class Diagram.
