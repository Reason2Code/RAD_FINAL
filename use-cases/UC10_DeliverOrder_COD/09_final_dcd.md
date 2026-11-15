# Use Case #10: Final Design Class Diagram (Final DCD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.4.5)

---

## 1. Final Design Class Diagram

```mermaid
classDiagram
    direction TB

    class ShipperMobileView {
        +displayDispatchAlert(dto: DispatchDTO) void
        +onAcceptJobClick(dispatchId: string) void
        +onScanQrClick(barcode: string) void
        +onDropoffSubmit(sig: byte[], cash: decimal) void
        +onReportFailureClick(reason: string, photo: byte[]) void
        +showErrorAlert(message: string) void
    }

    class CashierReconciliationView {
        +displayDriverDailySummary(shipperId: string) void
        +onConfirmCashDeposit(amount: decimal) void
        +printShiftReceipt() void
    }

    class ShipperDeliveryController {
        -IDeliveryDispatchService dispatchService
        -ICashLedgerService cashService
        +acceptDispatch(request: AcceptDispatchRequestDTO) IActionResult
        +confirmPickup(request: ConfirmPickupRequestDTO) IActionResult
        +updateLocation(request: UpdateLocationDTO) IActionResult
        +confirmDropoff(request: ConfirmDropoffRequestDTO) IActionResult
        +reportFailure(request: ReportFailureRequestDTO) IActionResult
        +reconcileShift(shipperId: string, cash: decimal) IActionResult
    }

    class DeliveryDispatchService {
        -IDeliveryRepository deliveryRepo
        -ICashLedgerService cashService
        +dispatchNearestShipper(orderId: string, hubId: string) bool
        +acceptDeliveryDispatch(dispatchId: string, shipperId: string) DispatchDTO
        +confirmHubPickup(orderId: string, scannedQr: string, shipperId: string) PickupStatusDTO
        +updateTransitLocation(orderId: string, lat: double, lng: double) bool
        +confirmDeliveryDropoff(orderId: string, paymentMode: string, cash: decimal, sig: string) DeliveryReceiptDTO
        +reportDeliveryFailure(orderId: string, reason: string, photoUri: string) FailureReportDTO
    }

    class CashLedgerService {
        -ICashLedgerRepository ledgerRepo
        -IDeliveryRepository deliveryRepo
        +recordCodCollection(shipperId: string, orderId: string, amount: decimal) bool
        +getUnremittedCashBalance(shipperId: string) decimal
        +canAcceptMoreCod(shipperId: string, amount: decimal) bool
        +reconcileShiftCash(shipperId: string, cashHandedOver: decimal) ShiftReconciliationDTO
    }

    class DeliveryAssignment {
        -string assignmentId
        -string orderId
        -string shipperId
        -DateTime dispatchTime
        -DateTime pickupTime
        -DateTime deliveredTime
        -string deliveryStatus
        -decimal codCashCollected
        -string customerSignatureUrl
        +markPickedUp() void
        +markDelivered(cash: decimal, sigUrl: string) void
        +markFailed(reason: string) void
        +getDeliveryStatus() string
        +getCashCollected() decimal
    }

    class Shipper {
        -string shipperId
        -string fullName
        -string phone
        -string vehiclePlate
        -decimal dailyCashBalance
        -string currentStatus
        +creditCash(amount: decimal) void
        +resetDailyBalance() void
        +getDailyCashBalance() decimal
        +isAvailable() bool
    }

    class CashLedgerEntry {
        -string entryId
        -string shipperId
        -string orderId
        -decimal amount
        -DateTime timestamp
        -string entryType
        +getAmount() decimal
    }

    class DispatchDTO {
        +string dispatchId
        +string orderId
        +string hubAddress
        +string rackCode
        +string customerAddress
        +decimal estimatedFee
    }

    class DeliveryReceiptDTO {
        +string orderId
        +string deliveryStatus
        +DateTime deliveredTimestamp
        +decimal codCashRecorded
        +string customerSignatureUrl
    }

    class IDeliveryRepository {
        <<interface>>
        +getAssignmentById(id: string) DeliveryAssignment
        +getAssignmentByOrder(orderId: string) DeliveryAssignment
        +updateAssignment(assignment: DeliveryAssignment) bool
        +getShipperById(shipperId: string) Shipper
        +updateShipper(shipper: Shipper) bool
        +getIdleShippersInRadius(lat: double, lng: double, radiusKm: double) List~Shipper~
    }

    class SqlDeliveryRepository {
        -DbContext dbContext
        +getAssignmentById(id: string) DeliveryAssignment
        +getAssignmentByOrder(orderId: string) DeliveryAssignment
        +updateAssignment(assignment: DeliveryAssignment) bool
        +getShipperById(shipperId: string) Shipper
        +updateShipper(shipper: Shipper) bool
        +getIdleShippersInRadius(lat: double, lng: double, radiusKm: double) List~Shipper~
    }

    class ICashLedgerRepository {
        <<interface>>
        +insertLedgerEntry(entry: CashLedgerEntry) bool
        +getDailyLedgerByShipper(shipperId: string, date: DateTime) List~CashLedgerEntry~
    }

    %% Associations & Dependencies
    ShipperMobileView ..> ShipperDeliveryController : invokes
    CashierReconciliationView ..> ShipperDeliveryController : invokes
    ShipperDeliveryController ..> DeliveryDispatchService : delegates
    ShipperDeliveryController ..> CashLedgerService : delegates

    DeliveryDispatchService ..> IDeliveryRepository : accesses
    DeliveryDispatchService ..> CashLedgerService : coordinates
    DeliveryDispatchService --> DeliveryAssignment : orchestrates

    CashLedgerService ..> ICashLedgerRepository : persists
    CashLedgerService --> Shipper : updates
    CashLedgerService --> CashLedgerEntry : creates

    DeliveryAssignment "0..*" -- "1" Shipper : undertaken by
    SqlDeliveryRepository ..|> IDeliveryRepository : implements
```

---

## 2. Design Verification & Traceability
* **Traceability to SSD (`03_ssd.md`)**: Methods on `DeliveryDispatchService` (`acceptDeliveryDispatch`, `confirmHubPickup`, `updateTransitLocation`, `confirmDeliveryDropoff`, `reportDeliveryFailure`) directly correspond to the system sequence diagram input messages and return DTOs.
* **Traceability to DSD (`08_design_sequence_diagram.md`)**: The sequence of method invocations between `ShipperDeliveryController`, `DeliveryDispatchService`, `CashLedgerService`, `DeliveryAssignment`, and repositories matches every lifeline in the sequence diagram.
* **Separation of Concerns**: Financial cash ledger mutations are isolated within `CashLedgerService` and `CashLedgerEntry`, guaranteeing that changes to payment business rules do not destabilize proximity dispatch algorithms.
