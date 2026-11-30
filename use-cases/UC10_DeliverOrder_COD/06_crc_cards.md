# Use Case #10: Class-Responsibility-Collaboration (CRC) Cards

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.4.3)

---

## 1. Object-Oriented Design (CRC Cards)
CRC Cards document class encapsulation, low coupling, and Information Expert pattern for Use Case #10:

---

### CRC Card 1: `ShipperMobileView` (Boundary Layer)
| Class: **`ShipperMobileView`** | Superclass: `MobileScreenComponent` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Display incoming proximity dispatch offers with countdown timer (30s). | `ShipperDeliveryController` |
| 2. Activate mobile camera for QR barcode scanning at hub staging racks. | `DispatchDTO` |
| 3. Stream real-time GPS coordinates via device geolocation sensor. | `PickupStatusDTO` |
| 4. Capture customer signature input on touch canvas and COD cash entered. | `DeliveryReceiptDTO` |

---

### CRC Card 2: `ShipperDeliveryController` (Controller Layer)
| Class: **`ShipperDeliveryController`** | Superclass: `ControllerBase` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Receive HTTP/WebSocket endpoints from mobile drivers and hub cashiers. | `ShipperMobileView` |
| 2. Validate input payloads (e.g. non-null `orderId`, valid signature bytes). | `DeliveryDispatchService` |
| 3. Delegate dropoff completion to dispatch and financial cash services. | `CashLedgerService` |
| 4. Return serialized DTO receipts and error codes to client devices. | `CashierReconciliationView` |

---

### CRC Card 3: `DeliveryDispatchService` (Domain Service Layer)
| Class: **`DeliveryDispatchService`** | Superclass: `None (Domain Service)` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Query available idle drivers within a 3.0 km geofence of the hub. | `IDeliveryRepository` |
| 2. Validate scanned bag QR hash against stored order barcode. | `DeliveryAssignment` |
| 3. Orchestrate transition of `Order` status to `PICKED_UP_IN_TRANSIT` and `DELIVERED`. | `Order` |
| 4. Trigger `CashLedgerService` when cash collection is confirmed. | `CashLedgerService` |
| 5. Process failed delivery reports with uploaded photo evidence. | `INotificationService` |

---

### CRC Card 4: `CashLedgerService` (Domain Financial Service Layer)
| Class: **`CashLedgerService`** | Superclass: `None (Domain Service)` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Verify driver unremitted cash balance against the 500,000 VND safety ceiling. | `ICashLedgerRepository` |
| 2. Credit driver daily cash ledger upon successful COD handoff. | `Shipper` |
| 3. Reconcile physical cash deposited by driver at hub cashier at shift-end. | `CashierReconciliationView` |
| 4. Flag financial audit discrepancies if physical cash $\ne$ expected COD total. | |

---

### CRC Card 5: `DeliveryAssignment` (Domain Association Entity Layer)
| Class: **`DeliveryAssignment`** | Superclass: `Entity` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Encapsulate dynamic linkage between an `Order` and its assigned `Shipper`. | `Order` |
| 2. Maintain dispatch, pickup, transit, and dropoff audit timestamps. | `Shipper` |
| 3. Record collected COD cash balance and customer signature URL. | |
| 4. Enforce state transitions (`ACCEPTED` $\rightarrow$ `IN_TRANSIT` $\rightarrow$ `DELIVERED`). | |

---

### CRC Card 6: `IDeliveryRepository` (Data Access Contract Layer)
| Class: **`IDeliveryRepository`** | Superclass: `Interface` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Retrieve delivery assignment records by order ID or assignment ID. | `DeliveryAssignment` |
| 2. Spatial query for active drivers located within a radius of hub coordinates. | `Shipper` |
| 3. Persist updated transit states, arrival times, and dropoff timestamps. | `SqlDeliveryRepository` |
| 4. Update shipper daily cash balance and current availability status. | |
