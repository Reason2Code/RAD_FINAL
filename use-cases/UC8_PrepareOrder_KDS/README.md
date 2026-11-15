# Use Case #8: Prepare an Order and Mark Ready (Kitchen KDS)

**Assigned Owner**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — SPRINT MASTER)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Report Sections**: Section II (2.2.3) & Section III (3.3)

---

## Required Artifact Checklist for UC #8

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [ ] `01_description.md`: Fully Developed Use Case Description (Pre: Order CONFIRMED; Post: Order READY_FOR_PICKUP, rackCode assigned).
- [ ] `02_activity_diagram.puml` (and `.png`): Split into Broth/Grill/Assembly station tickets, parallel cooking, warm-rack staging.
- [ ] `03_ssd.puml` (and `.png`): System Sequence Diagram with signatures:
  * `getStationOrderQueue(hubId, stationId): List<PrepTicketDTO>`
  * `startItemPreparation(orderId, itemId, staffId): boolean`
  * `reportIngredientStockout(itemId, hubId, reason): AlertDTO`
  * `markOrderReady(orderId, hubId, rackCode): OrderReadyDTO`
- [ ] `04_state_machine.puml` (and `.png`): `OrderFulfillmentState` (`CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `ALL_ITEMS_COOKED` $\rightarrow$ `PACKAGED_AND_RACKED` $\rightarrow$ `READY_FOR_PICKUP`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [ ] `05_design_classes.md`: Tabulation of View (`KitchenDisplayView`), Controller (`KitchenOrderController`), Domain (`KitchenFulfillmentService`, `PrepTicket`, `Order`), Data Access (`IKitchenRepository`, `SqlKitchenRepository`).
- [ ] `06_crc_cards.md`: Class-Responsibility-Collaboration cards documenting coupling and information expert.
- [ ] `07_layered_dcd.puml` (and `.png`): 3-Layer Design Class Diagram.
- [ ] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram for `markOrderReady()`.
- [ ] `09_final_dcd.puml` (and `.png`): Final Design Class Diagram with visibilities (`+`, `-`, `#`), types, and multiplicities.
