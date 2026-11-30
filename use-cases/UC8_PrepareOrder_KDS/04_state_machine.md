# Use Case #8: State Machine Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.3)

---

## 1. Order Fulfillment Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> PLACED : Customer submits order & cart
    
    PLACED --> CONFIRMED : paymentAuthorized() / splitIntoStationTickets()
    
    state "CONFIRMED (Queued on KDS)" as CONFIRMED
    state "PREPARING (Cooking in Progress)" as PREPARING
    state "ALL_ITEMS_COOKED (Awaiting Packaging)" as ALL_ITEMS_COOKED
    state "PACKAGED_AND_RACKED (Assigned to Rack)" as PACKAGED_AND_RACKED
    state "READY_FOR_PICKUP (Notified Shipper)" as READY_FOR_PICKUP
    state "CANCELLED (Stockout Refund)" as CANCELLED

    CONFIRMED --> PREPARING : startItemPreparation() [ticketStatus = IN_PREPARATION]
    
    PREPARING --> PREPARING : completeItemPreparation() [some tickets still pending]
    PREPARING --> ALL_ITEMS_COOKED : completeItemPreparation() [all tickets cooked == true] / soundAssemblyChime()
    
    PREPARING --> CANCELLED : reportStockout() [no ingredient substitution] / initiateRefund()
    
    ALL_ITEMS_COOKED --> PACKAGED_AND_RACKED : scanBagBarcode(orderBarcode) / printThermalSticker()
    
    PACKAGED_AND_RACKED --> READY_FOR_PICKUP : assignStagingRack(rackCode) / notifyShipperDispatch()
    
    READY_FOR_PICKUP --> [*] : shipperScansRackQR() [Handoff to UC #10: Deliver Order]
    CANCELLED --> [*]
```

---

## 2. State Transition Table

| Current State | Triggering Event | Guard Condition | Target State | Action / Output |
| :--- | :--- | :--- | :--- | :--- |
| `PLACED` | `paymentAuthorized()` | Gateway status == Success | `CONFIRMED` | Parse items and generate station `PrepTicket` records. |
| `CONFIRMED` | `startItemPreparation()` | Station cook claims ticket | `PREPARING` | Set ticket start timestamp; display timer on KDS. |
| `PREPARING` | `completeItemPreparation()` | Remaining station tickets > 0 | `PREPARING` | Record cooked time for specific station item. |
| `PREPARING` | `completeItemPreparation()` | All station tickets marked `COOKED` | `ALL_ITEMS_COOKED` | Play assembly chime; display consolidated order packing checklist. |
| `PREPARING` | `reportStockout()` | Key ingredient depleted; no substitute | `CANCELLED` | Alert Hub Manager; deactivate menu item; initiate customer refund. |
| `ALL_ITEMS_COOKED` | `scanBagBarcode()` | Dishes verified against checklist | `PACKAGED_AND_RACKED`| Seal bag with tamper sticker; request rack slot assignment. |
| `PACKAGED_AND_RACKED`| `assignStagingRack()` | Physical rack slot valid & empty | `READY_FOR_PICKUP` | Update `order.rackCode`; publish dispatch event for proximity shippers. |
| `READY_FOR_PICKUP` | `shipperScansRackQR()`| Shipper assignment verified | *(In Transit)* | Custody handed off to Shipper (Trigger for UC #10). |
