# Use Case #8: System Sequence Diagram (SSD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.3)

---

## 1. System Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Staff as Kitchen Staff
    participant Sys as :System

    Note over Staff, Sys: Scenario 1: Station Cook Claims and Cooks Dishes
    Staff->>Sys: getStationOrderQueue(hubId, stationId)
    activate Sys
    Sys-->>Staff: ticketList: List<PrepTicketDTO>
    deactivate Sys

    Staff->>Sys: startItemPreparation(orderId, ticketId, staffId)
    activate Sys
    Sys-->>Staff: prepStarted: boolean
    deactivate Sys

    alt Normal Cooking Completion
        Staff->>Sys: completeItemPreparation(orderId, ticketId)
        activate Sys
        Sys-->>Staff: itemCooked: boolean
        deactivate Sys
    else Exception: Ingredient Depleted
        Staff->>Sys: reportIngredientStockout(itemId, hubId, reason)
        activate Sys
        Sys-->>Staff: stockoutAlert: AlertDTO
        deactivate Sys
    end

    Note over Staff, Sys: Scenario 2: Assembly Staff Racks and Marks Order Ready
    Staff->>Sys: getOrderAssemblyStatus(orderId)
    activate Sys
    Sys-->>Staff: assemblyStatus: AssemblyStatusDTO
    deactivate Sys

    Staff->>Sys: markOrderReady(orderId, hubId, rackCode, staffId)
    activate Sys
    Sys-->>Staff: orderReadyResult: OrderReadyDTO
    deactivate Sys
```

---

## 2. Input/Output Message Dictionary

| Message Signature | Description | Return Value / DTO |
| :--- | :--- | :--- |
| `getStationOrderQueue(hubId: string, stationId: string)` | Station cook requests active queue of tickets for their cooking station. | `ticketList`: List of tickets with ticket ID, dish name, quantity, customer notes, and priority time. |
| `startItemPreparation(orderId: string, ticketId: string, staffId: string)` | Cook signals they have started cooking the item. | `prepStarted`: Returns `true` if ticket successfully locked and moved to `IN_PREPARATION`. |
| `completeItemPreparation(orderId: string, ticketId: string)` | Cook signals dish preparation is finished and placed on pass counter. | `itemCooked`: Returns `true` if ticket marked `COOKED`; updates parent order aggregation. |
| `reportIngredientStockout(itemId: string, hubId: string, reason: string)` | Cook reports ingredient shortage. | `stockoutAlert`: Deactivates menu item across platform and alerts Hub Manager. |
| `getOrderAssemblyStatus(orderId: string)` | Assembly staff scans ticket to verify if all multi-brand station items are ready. | `assemblyStatus`: Contains order item checklist, completion percentage, and thermal packing guide. |
| `markOrderReady(orderId: string, hubId: string, rackCode: string, staffId: string)` | Assembly staff registers bagged order to staging rack slot. | `orderReadyResult`: Confirms order status = `READY_FOR_PICKUP`, records rack code, and triggers dispatch. |
