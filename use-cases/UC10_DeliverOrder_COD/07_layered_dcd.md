# Use Case #10: Layered Design Class Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.4.2)

---

## 1. Three-Layer Design Class Diagram

```mermaid
classDiagram
    direction TB

    %% ==========================================
    %% VIEW LAYER
    %% ==========================================
    class ShipperMobileView {
        +displayDispatchAlert(dto: DispatchDTO) void
        +onAcceptJobClick(dispatchId: string) void
        +onScanQrClick(barcode: string) void
        +onDropoffSubmit(sig: byte[], cash: decimal) void
        +onReportFailureClick(reason: string, photo: byte[]) void
    }
    class CashierReconciliationView {
        +displayDriverDailySummary(shipperId: string) void
        +onConfirmCashDeposit(amount: decimal) void
        +printShiftReceipt() void
    }

    %% ==========================================
    %% CONTROLLER LAYER
    %% ==========================================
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

    %% ==========================================
    %% DOMAIN LAYER
    %% ==========================================
    class DeliveryDispatchService {
        -IDeliveryRepository deliveryRepo
        -ICashLedgerService cashService
        +dispatchNearestShipper(orderId: string, hubId: string) bool
        +acceptDeliveryDispatch(dispatchId: string, shipperId: string) DispatchDTO
        +confirmHubPickup(orderId: string, scannedQr: string, shipperId: string) PickupStatusDTO
        +confirmDeliveryDropoff(orderId: string, paymentMode: string, cash: decimal, sig: string) DeliveryReceiptDTO
        +reportDeliveryFailure(orderId: string, reason: string, photo: string) FailureReportDTO
    }

    class CashLedgerService {
        -ICashLedgerRepository ledgerRepo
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
        +markPickedUp() void
        +markDelivered(cash: decimal, sigUrl: string) void
        +markFailed(reason: string) void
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

    %% ==========================================
    %% DATA ACCESS LAYER
    %% ==========================================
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

    %% Relationships
    ShipperMobileView ..> ShipperDeliveryController : invokes
    CashierReconciliationView ..> ShipperDeliveryController : invokes
    ShipperDeliveryController ..> DeliveryDispatchService : delegates
    ShipperDeliveryController ..> CashLedgerService : delegates

    DeliveryDispatchService ..> IDeliveryRepository : accesses (DIP)
    DeliveryDispatchService --> DeliveryAssignment : manages
    DeliveryDispatchService ..> CashLedgerService : collaborates
    CashLedgerService ..> ICashLedgerRepository : accesses (DIP)
    CashLedgerService --> Shipper : updates balance

    DeliveryAssignment "0..*" -- "1" Shipper : undertaken by
    SqlDeliveryRepository ..|> IDeliveryRepository : implements
```

---

## 2. Layering Compliance Notes
1. **View Isolation**: Neither the mobile view nor the cashier reconciliation view interacts directly with the database. All operations travel through `ShipperDeliveryController`.
2. **Financial Logic Decoupling**: COD collection rules and balance ceilings are encapsulated in `CashLedgerService` rather than mixing accounting logic into dispatch routing.
3. **Repository Abstractions**: Both `IDeliveryRepository` and `ICashLedgerRepository` enforce dependency inversion, ensuring data access details remain independent of business rules.
