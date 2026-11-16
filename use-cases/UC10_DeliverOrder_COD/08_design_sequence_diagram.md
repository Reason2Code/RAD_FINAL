# Use Case #10: Design Sequence Diagram (DSD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.4.4)

---

## 1. Multi-Object Design Sequence Diagram: `confirmDeliveryDropoff`

This sequence diagram details the three-layer object interactions when a Shipper completes a doorstep delivery, validates COD cash collection under the 500,000 VND cap, captures customer signature, and updates financial ledgers.

```mermaid
sequenceDiagram
    autonumber
    actor Driver as Delivery Shipper
    participant View as :ShipperMobileView
    participant Ctrl as :ShipperDeliveryController
    participant Svc as :DeliveryDispatchService
    participant CashSvc as :CashLedgerService
    participant Asgn as currentAssignment:DeliveryAssignment
    participant Ship as currentDriver:Shipper
    participant Repo as :IDeliveryRepository
    participant LedgerRepo as :ICashLedgerRepository

    Driver->>View: onDropoffSubmit(signatureBytes, cashCollected)
    activate View

    View->>Ctrl: confirmDropoff(requestDTO)
    activate Ctrl

    Ctrl->>Svc: confirmDeliveryDropoff(orderId, paymentMode, cashCollected, signatureUrl)
    activate Svc

    Svc->>Repo: getAssignmentByOrder(orderId)
    activate Repo
    Repo-->>Svc: currentAssignment
    deactivate Repo

    Svc->>Asgn: markDelivered(cashCollected, signatureUrl)
    activate Asgn
    Asgn-->>Svc: void (deliveryStatus = DELIVERED, deliveredTime = now)
    deactivate Asgn

    alt Order is Cash on Delivery (COD)
        Svc->>CashSvc: recordCodCollection(shipperId, orderId, cashCollected)
        activate CashSvc
        CashSvc->>Repo: getShipperById(shipperId)
        activate Repo
        Repo-->>CashSvc: currentDriver
        deactivate Repo

        CashSvc->>Ship: creditCash(cashCollected)
        activate Ship
        Ship-->>CashSvc: void (dailyCashBalance updated)
        deactivate Ship

        CashSvc->>Repo: updateShipper(currentDriver)
        activate Repo
        Repo-->>CashSvc: true
        deactivate Repo

        CashSvc->>LedgerRepo: insertLedgerEntry(newCashEntry)
        activate LedgerRepo
        LedgerRepo-->>CashSvc: true
        deactivate LedgerRepo

        CashSvc-->>Svc: true (financial ledger locked)
        deactivate CashSvc
    end

    Svc->>Repo: updateAssignment(currentAssignment)
    activate Repo
    Repo-->>Svc: true (persisted to SQL DB)
    deactivate Repo

    Svc-->>Ctrl: receiptDTO (status = DELIVERED)
    deactivate Svc

    Ctrl-->>View: 200 OK (receiptDTO)
    deactivate Ctrl

    View-->>Driver: showSuccess("Delivery Complete! Shift Balance Updated")
    deactivate View
```

---

## 2. Interaction Walkthrough
1. **User Gesture (View)**: The driver taps submit after capturing the customer signature and entering collected cash.
2. **Controller Layer**: `ShipperDeliveryController` receives the request, parses the DTO, and invokes `confirmDeliveryDropoff(...)` on the dispatch domain service.
3. **Assignment State Mutation**: `DeliveryDispatchService` retrieves `currentAssignment` and calls `markDelivered(...)` on the entity, encapsulating timestamp and status rules.
4. **Conditional COD Financial Logic**:
   - If the order was COD, the service delegates cash accounting to `CashLedgerService`.
   - `CashLedgerService` retrieves the `Shipper` entity, increments `dailyCashBalance`, saves the updated driver record, and appends an immutable transaction record to `ICashLedgerRepository`.
5. **Persistence**: The updated `DeliveryAssignment` is persisted via `IDeliveryRepository.updateAssignment(...)`.
6. **Confirmation**: A serialized `DeliveryReceiptDTO` is returned to the mobile app, concluding the job and updating the driver's on-screen cash earnings.
