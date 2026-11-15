# Use Case #8: Prepare an Order and Mark Ready (Kitchen KDS)

**Assigned Owner**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — SPRINT MASTER)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Report Sections**: Section II (2.2.3) & Section III (3.3)

---

## Required Artifact Checklist for UC #8

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [x] [01_description.md](01_description.md): Fully Developed Use Case Description (Pre: Order `CONFIRMED`; Post: Order `READY_FOR_PICKUP`, `rackCode` assigned).
- [x] [02_activity_diagram.md](02_activity_diagram.md): Parallel cooking, Broth/Grill station splitting, staging rack handoff (Mermaid).
- [x] [03_ssd.md](03_ssd.md): System Sequence Diagram with typed method signatures and DTO returns (Mermaid).
- [x] [04_state_machine.md](04_state_machine.md): `OrderFulfillmentState` lifecycle (`CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `ALL_ITEMS_COOKED` $\rightarrow$ `PACKAGED_AND_RACKED` $\rightarrow$ `READY_FOR_PICKUP`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [x] [05_design_classes.md](05_design_classes.md): Three-Layer Class Catalog (`KitchenDisplayView`, `KitchenOrderController`, `KitchenFulfillmentService`, `IKitchenRepository`, `SqlKitchenRepository`).
- [x] [06_crc_cards.md](06_crc_cards.md): Class-Responsibility-Collaboration cards documenting information expert and low coupling.
- [x] [07_layered_dcd.md](07_layered_dcd.md): Three-Layer Design Class Diagram partitioned by View, Controller, Domain, and Data Access (Mermaid).
- [x] [08_design_sequence_diagram.md](08_design_sequence_diagram.md): Multi-object sequence diagram for `markOrderReady()` with async dispatch notification (Mermaid).
- [x] [09_final_dcd.md](09_final_dcd.md): Final Design Class Diagram with UML visibilities, argument types, and return types (Mermaid).
