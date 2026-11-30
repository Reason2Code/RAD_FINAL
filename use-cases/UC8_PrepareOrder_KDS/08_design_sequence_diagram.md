# Use Case #8: Design Sequence Diagram (DSD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.3.4)

---

## 1. Multi-Object Design Sequence Diagram: `markOrderReady`

This sequence diagram details the three-layer object interactions when Assembly Staff packages an order, assigns it to a physical staging rack slot, and transitions its status to `READY_FOR_PICKUP`.

```mermaid
sequenceDiagram
    autonumber
    actor Staff as Assembly Staff
    participant View as :StagingRackScannerView
    participant Ctrl as :KitchenOrderController
    participant Svc as :KitchenFulfillmentService
    participant Repo as :IKitchenRepository
    participant Ord as currentOrder:Order
    participant Event as :DispatchEventPublisher

    Staff->>View: onRackSlotScanned(orderBarcode, rackCode)
    activate View

    View->>Ctrl: markReady(requestDTO)
    activate Ctrl

    Ctrl->>Svc: markOrderReady(orderId, hubId, rackCode, staffId)
    activate Svc

    Svc->>Repo: getOrderById(orderId)
    activate Repo
    Repo-->>Svc: currentOrder
    deactivate Repo

    Svc->>Svc: checkAllItemsCooked(orderId)
    Note right of Svc: Confirms all station tickets == COOKED

    Svc->>Ord: markReadyForPickup(rackCode)
    activate Ord
    Ord-->>Svc: void (status = READY_FOR_PICKUP, readyTime = now)
    deactivate Ord

    Svc->>Repo: updateOrder(currentOrder)
    activate Repo
    Repo-->>Svc: true (persisted to SQL DB)
    deactivate Repo

    Svc->>Event: publishOrderReadyEvent(orderId, hubId, rackCode)
    activate Event
    Note right of Event: Triggers Proximity Shipper Dispatch (UC #10)
    Event-->>Svc: eventPublished
    deactivate Event

    Svc-->>Ctrl: orderReadyDTO
    deactivate Svc

    Ctrl-->>View: 200 OK (orderReadyDTO)
    deactivate Ctrl

    View-->>Staff: showConfirmation("Order Racked at " + rackCode)
    deactivate View
```

---

## 2. Interaction Walkthrough
1. **User Gesture (View)**: Assembly Staff scans the order bag barcode and the physical rack barcode (e.g. `RACK-A03`) on the mobile/scanner view.
2. **Controller Coordination**: `KitchenOrderController` unpacks `MarkReadyRequestDTO` and calls `markOrderReady(...)` on `KitchenFulfillmentService`.
3. **Information Expert & Guard Check**: `KitchenFulfillmentService` loads `currentOrder` from the repository and verifies that all related `PrepTicket` records are indeed `COOKED`.
4. **Domain State Mutation**: The domain service invokes `markReadyForPickup(rackCode)` directly on the `Order` entity, encapsulating state logic inside the domain model.
5. **Persistence**: The updated `Order` entity is saved via `IKitchenRepository.updateOrder(...)`.
6. **Decoupled Asynchronous Dispatch Event**: The service invokes `DispatchEventPublisher`, notifying the proximity dispatch engine to summon the assigned delivery shipper without tightly coupling kitchen operations to the shipper subsystem.
