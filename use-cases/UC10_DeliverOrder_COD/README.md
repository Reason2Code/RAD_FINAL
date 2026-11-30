# Use Case #10: Deliver an Order (Shipper Dispatch & COD)

**Assigned Owner**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — SPRINT MASTER)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Video Presentation Topic**: Chosen by Member 2 for Part 3 Presentation & Demo  
**Report Sections**: Section II (2.2.4) & Section III (3.4)

---

## Required Artifact Checklist for UC #10

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [x] [01_description.md](01_description.md): Fully Developed Use Case Description (Pre: `READY_FOR_PICKUP`; Post: `DELIVERED` / `FAILED_DELIVERY`, COD cash logged under 500k cap).
- [x] [02_activity_diagram.md](02_activity_diagram.md): Automated proximity dispatch, rack QR custody verification, transit, drop-off cash collection, failed delivery fallback (Mermaid).
- [x] [03_ssd.md](03_ssd.md): System Sequence Diagram with typed method signatures and DTO returns (Mermaid).
- [x] [04_state_machine.md](04_state_machine.md): `DeliveryAssignmentLifecycle` state machine (`BROADCASTED` $\rightarrow$ `ACCEPTED` $\rightarrow$ `IN_TRANSIT` $\rightarrow$ `DELIVERED` $\rightarrow$ `COD_RECONCILED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [x] [05_design_classes.md](05_design_classes.md): Three-Layer Class Catalog (`ShipperMobileView`, `ShipperDeliveryController`, `DeliveryDispatchService`, `CashLedgerService`, `DeliveryAssignment`, `IDeliveryRepository`, `SqlDeliveryRepository`).
- [x] [06_crc_cards.md](06_crc_cards.md): Class-Responsibility-Collaboration cards documenting coupling, financial separation, and Information Expert.
- [x] [07_layered_dcd.md](07_layered_dcd.md): Three-Layer Design Class Diagram partitioned by View, Controller, Domain, and Data Access (Mermaid).
- [x] [08_design_sequence_diagram.md](08_design_sequence_diagram.md): Multi-object sequence diagram for `confirmDeliveryDropoff()` with COD ledger mutation (Mermaid).
- [x] [09_final_dcd.md](09_final_dcd.md): Final Design Class Diagram with UML visibilities, argument types, and return types (Mermaid).
