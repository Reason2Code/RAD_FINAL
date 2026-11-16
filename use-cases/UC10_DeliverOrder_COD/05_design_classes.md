# Use Case #10: Three-Layer Design Classes

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.4.1)

---

## 1. Architectural Overview
This design implements a clean **Three-Layer Architecture** strictly adhering to Satzinger 7th Edition:
$$\text{View (Mobile/Web)} \longrightarrow \text{Controller} \longrightarrow \text{Domain Layer (Dispatch \& Ledger Services)} \longrightarrow \text{Data Access Layer (Repositories)}$$

The design isolates mobile UI interactions from direct database access and cleanly decouples delivery transit tracking from accounting ledger mutations.

---

## 2. Layered Class Catalog

### Layer 1: View / Presentation Layer (UI Boundary)
| Class Name | Role / Description | Key Methods / Events |
| :--- | :--- | :--- |
| **`ShipperMobileView`** | Cross-platform mobile app interface (React Native/Flutter) used by delivery drivers. Features map routing, camera scanner, and signature canvas. | • `displayDispatchAlert(dto: DispatchDTO): void`<br>• `onAcceptJobClick(dispatchId: string): void`<br>• `onScanQrClick(barcode: string): void`<br>• `onDropoffSubmit(signature: byte[], cash: decimal): void`<br>• `onReportFailureClick(reason: string, photo: byte[]): void` |
| **`CashierReconciliationView`**| Desktop/tablet web interface used by Hub Cashier at shift-end (21:00) to verify physical cash remittances against recorded COD orders. | • `displayDriverDailySummary(shipperId: string): void`<br>• `onConfirmCashDeposit(amount: decimal): void`<br>• `printShiftReconciliationReceipt(): void` |

---

### Layer 2: Controller Layer
| Class Name | Role / Description | Key Methods / Endpoints |
| :--- | :--- | :--- |
| **`ShipperDeliveryController`** | GRASP controller orchestrating dispatch offers, pickup confirmations, live GPS coordinates, and delivery completion. | • `acceptDispatch(request: AcceptDispatchRequestDTO): IActionResult`<br>• `confirmPickup(request: ConfirmPickupRequestDTO): IActionResult`<br>• `updateLocation(request: UpdateLocationDTO): IActionResult`<br>• `confirmDropoff(request: ConfirmDropoffRequestDTO): IActionResult`<br>• `reportFailure(request: ReportFailureRequestDTO): IActionResult`<br>• `reconcileShift(shipperId: string, cashRemitted: decimal): IActionResult` |

---

### Layer 3: Domain Layer (Business Logic & Entities)
| Class Name | Role / Description | Attributes & Methods |
| :--- | :--- | :--- |
| **`DeliveryDispatchService`**| Domain service handling driver selection, proximity matching within 3km, QR validation, and drop-off completion. | • `+ dispatchNearestShipper(orderId: string, hubId: string): boolean`<br>• `+ acceptDeliveryDispatch(dispatchId: string, shipperId: string): DispatchDTO`<br>• `+ confirmHubPickup(orderId: string, scannedQr: string, shipperId: string): PickupStatusDTO`<br>• `+ confirmDeliveryDropoff(orderId: string, paymentMode: string, cashCollected: decimal, signature: string): DeliveryReceiptDTO`<br>• `+ reportDeliveryFailure(orderId: string, reason: string, photoUri: string): FailureReportDTO` |
| **`CashLedgerService`** | Dedicated financial domain service enforcing the 500,000 VND COD cap and logging shipper cash debits/credits. | • `+ recordCodCollection(shipperId: string, orderId: string, amount: decimal): boolean`<br>• `+ getUnremittedCashBalance(shipperId: string): decimal`<br>• `+ canAcceptMoreCod(shipperId: string, orderAmount: decimal): boolean`<br>• `+ reconcileShiftCash(shipperId: string, cashHandedOver: decimal): ShiftReconciliationDTO` |
| **`DeliveryAssignment`** | Association class linking `Order` and `Shipper` with transit state and audit timestamps. | • `- assignmentId: string`<br>• `- orderId: string`<br>• `- shipperId: string`<br>• `- dispatchTime: DateTime`<br>• `- pickupTime: DateTime`<br>• `- deliveredTime: DateTime`<br>• `- deliveryStatus: string`<br>• `- codCashCollected: decimal`<br>• `- customerSignatureUrl: string`<br>• `+ markPickedUp(): void`<br>• `+ markDelivered(cash: decimal, sigUrl: string): void`<br>• `+ markFailed(reason: string): void` |
| **`Shipper`** | Entity representing the delivery driver. | • `- shipperId: string`<br>• `- fullName: string`<br>• `- phone: string`<br>• `- vehiclePlate: string`<br>• `- currentStatus: string`<br>• `- dailyCashBalance: decimal`<br>• `+ creditCash(amount: decimal): void`<br>• `+ resetDailyBalance(): void` |

---

### Layer 4: Data Access Layer (Persistence)
| Class Name | Role / Description | Key Methods |
| :--- | :--- | :--- |
| **`IDeliveryRepository`** | Abstract interface defining persistence operations for delivery assignments and drivers. | • `+ getAssignmentById(assignmentId: string): DeliveryAssignment`<br>• `+ getAssignmentByOrder(orderId: string): DeliveryAssignment`<br>• `+ updateAssignment(assignment: DeliveryAssignment): bool`<br>• `+ getShipperById(shipperId: string): Shipper`<br>• `+ updateShipper(shipper: Shipper): bool`<br>• `+ getIdleShippersInRadius(lat: double, lng: double, radiusKm: double): List<Shipper>` |
| **`SqlDeliveryRepository`**| Concrete repository implementation using SQL Server / PostgreSQL. | Implements all methods of `IDeliveryRepository`. |
| **`ICashLedgerRepository`** | Persistence contract for recording immutable financial cash ledger entries. | • `+ insertLedgerEntry(entry: CashLedgerEntry): bool`<br>• `+ getDailyLedgerByShipper(shipperId: string, date: DateTime): List<CashLedgerEntry>` |
