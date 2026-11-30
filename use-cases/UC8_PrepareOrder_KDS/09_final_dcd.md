# Use Case #8: Final Design Class Diagram (Final DCD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.3.5)

---

## 1. Final Design Class Diagram

```mermaid
classDiagram
    direction TB

    class KitchenDisplayView {
        +displayQueue(tickets: List~PrepTicketDTO~) void
        +onStartPrepClick(ticketId: string) void
        +onMarkCookedClick(ticketId: string) void
        +onReportStockoutClick(itemId: string) void
        +playChimeAlert() void
    }

    class StagingRackScannerView {
        +onBagBarcodeScanned(barcode: string) void
        +onRackSlotScanned(rackCode: string) void
        +showConfirmation(dto: OrderReadyDTO) void
        +showError(message: string) void
    }

    class KitchenOrderController {
        -IKitchenFulfillmentService fulfillmentService
        +getStationQueue(hubId: string, stationId: string) IActionResult
        +startPrep(orderId: string, ticketId: string, staffId: string) IActionResult
        +markCooked(orderId: string, ticketId: string) IActionResult
        +reportStockout(request: StockoutRequestDTO) IActionResult
        +markReady(request: MarkReadyRequestDTO) IActionResult
    }

    class KitchenFulfillmentService {
        -IKitchenRepository kitchenRepo
        -IDispatchEventPublisher dispatchPublisher
        +getStationOrderQueue(hubId: string, stationId: string) List~PrepTicketDTO~
        +startItemPreparation(orderId: string, ticketId: string, staffId: string) bool
        +completeItemPreparation(orderId: string, ticketId: string) bool
        +checkAllItemsCooked(orderId: string) bool
        +reportStockout(itemId: string, hubId: string, reason: string) AlertDTO
        +markOrderReady(orderId: string, hubId: string, rackCode: string, staffId: string) OrderReadyDTO
    }

    class Order {
        -string orderId
        -string hubId
        -string customerId
        -string orderStatus
        -string rackCode
        -DateTime orderTime
        -DateTime readyTime
        -decimal foodSubtotal
        -decimal deliveryFee
        -decimal finalTotal
        +markPreparing() void
        +markReadyForPickup(rackCode: string) void
        +cancelOrderStockout(reason: string) void
        +getOrderStatus() string
        +getRackCode() string
    }

    class PrepTicket {
        -string ticketId
        -string orderId
        -string itemId
        -string stationType
        -string ticketStatus
        -DateTime startTime
        -DateTime readyTime
        -string assignedStaffId
        +startPreparation(staffId: string) void
        +markCooked() void
        +getTicketStatus() string
        +getElapsedTimeMinutes() int
    }

    class PrepTicketDTO {
        +string ticketId
        +string dishName
        +int quantity
        +string specialInstructions
        +int elapsedMinutes
        +string priorityLevel
    }

    class OrderReadyDTO {
        +string orderId
        +string rackCode
        +DateTime readyTimestamp
        +bool shipperNotified
    }

    class IKitchenRepository {
        <<interface>>
        +getTicketsByStation(hubId: string, stationId: string) List~PrepTicket~
        +getTicketById(ticketId: string) PrepTicket
        +getTicketsByOrder(orderId: string) List~PrepTicket~
        +updateTicket(ticket: PrepTicket) bool
        +getOrderById(orderId: string) Order
        +updateOrder(order: Order) bool
    }

    class SqlKitchenRepository {
        -DbContext dbContext
        +getTicketsByStation(hubId: string, stationId: string) List~PrepTicket~
        +getTicketById(ticketId: string) PrepTicket
        +getTicketsByOrder(orderId: string) List~PrepTicket~
        +updateTicket(ticket: PrepTicket) bool
        +getOrderById(orderId: string) Order
        +updateOrder(order: Order) bool
    }

    class IDispatchEventPublisher {
        <<interface>>
        +publishOrderReadyEvent(orderId: string, hubId: string, rackCode: string) bool
    }

    %% Associations & Dependencies
    KitchenDisplayView ..> KitchenOrderController : calls
    StagingRackScannerView ..> KitchenOrderController : calls
    KitchenOrderController ..> KitchenFulfillmentService : delegates
    KitchenOrderController ..> PrepTicketDTO : transports
    KitchenOrderController ..> OrderReadyDTO : transports

    KitchenFulfillmentService ..> IKitchenRepository : accesses
    KitchenFulfillmentService ..> IDispatchEventPublisher : notifies
    KitchenFulfillmentService --> Order : orchestrates
    KitchenFulfillmentService --> PrepTicket : orchestrates

    Order "1" *-- "1..*" PrepTicket : owns

    SqlKitchenRepository ..|> IKitchenRepository : implements
```

---

## 2. Design Consistency & Verification
* **Consistency with SSD (`03_ssd.md`)**: The method signatures on `KitchenFulfillmentService` (`getStationOrderQueue`, `startItemPreparation`, `completeItemPreparation`, `markOrderReady`) match the SSD input and output messages 1-to-1.
* **Consistency with DSD (`08_design_sequence_diagram.md`)**: Every message sent between the Controller, Service, Domain Entity, and Repository in the sequence diagram corresponds to a concrete public method in this diagram.
* **Visibility Notation**: Standard UML visibilities are enforced: `+` for public API, `-` for private encapsulated fields, `#` for protected members.
