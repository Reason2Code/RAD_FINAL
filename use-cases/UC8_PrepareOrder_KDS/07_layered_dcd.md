# Use Case #8: Layered Design Class Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.3.2)

---

## 1. Three-Layer Design Class Diagram

```mermaid
classDiagram
    direction TB

    %% ==========================================
    %% VIEW LAYER
    %% ==========================================
    class KitchenDisplayView {
        +displayQueue(tickets: List~PrepTicketDTO~) void
        +onStartPrepClick(ticketId: string) void
        +onMarkCookedClick(ticketId: string) void
        +onReportStockoutClick(itemId: string) void
    }
    class StagingRackScannerView {
        +onBagBarcodeScanned(barcode: string) void
        +onRackSlotScanned(rackCode: string) void
        +showConfirmation(dto: OrderReadyDTO) void
    }

    %% ==========================================
    %% CONTROLLER LAYER
    %% ==========================================
    class KitchenOrderController {
        -IKitchenFulfillmentService fulfillmentService
        +getStationQueue(hubId: string, stationId: string) IActionResult
        +startPrep(orderId: string, ticketId: string, staffId: string) IActionResult
        +markCooked(orderId: string, ticketId: string) IActionResult
        +markReady(request: MarkReadyRequestDTO) IActionResult
    }

    %% ==========================================
    %% DOMAIN LAYER
    %% ==========================================
    class KitchenFulfillmentService {
        -IKitchenRepository kitchenRepo
        -IDispatchEventPublisher dispatchPublisher
        +getStationOrderQueue(hubId: string, stationId: string) List~PrepTicketDTO~
        +startItemPreparation(orderId: string, ticketId: string, staffId: string) bool
        +completeItemPreparation(orderId: string, ticketId: string) bool
        +checkAllItemsCooked(orderId: string) bool
        +markOrderReady(orderId: string, hubId: string, rackCode: string, staffId: string) OrderReadyDTO
    }

    class Order {
        -string orderId
        -string hubId
        -string orderStatus
        -string rackCode
        -DateTime readyTime
        +markPreparing() void
        +markReadyForPickup(rackCode: string) void
    }

    class PrepTicket {
        -string ticketId
        -string orderId
        -string stationType
        -string ticketStatus
        -DateTime startTime
        -DateTime readyTime
        +startPreparation(staffId: string) void
        +markCooked() void
    }

    class PrepTicketDTO {
        +string ticketId
        +string dishName
        +int quantity
        +string specialInstructions
        +int elapsedMinutes
    }

    class OrderReadyDTO {
        +string orderId
        +string rackCode
        +DateTime readyTimestamp
        +bool shipperNotified
    }

    %% ==========================================
    %% DATA ACCESS LAYER
    %% ==========================================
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

    %% ==========================================
    %% RELATIONSHIPS & DEPENDENCIES
    %% ==========================================
    KitchenDisplayView ..> KitchenOrderController : invokes
    StagingRackScannerView ..> KitchenOrderController : invokes
    KitchenOrderController ..> KitchenFulfillmentService : delegates to
    KitchenOrderController ..> PrepTicketDTO : uses
    KitchenOrderController ..> OrderReadyDTO : uses

    KitchenFulfillmentService ..> IKitchenRepository : uses (DIP)
    KitchenFulfillmentService --> Order : manages
    KitchenFulfillmentService --> PrepTicket : manages
    Order "1" *-- "1..*" PrepTicket : contains

    SqlKitchenRepository ..|> IKitchenRepository : implements
```

---

## 2. Layering Compliance Notes
1. **View $\rightarrow$ Controller**: The UI views invoke controller action methods via REST/WebSocket API endpoints. Views have zero awareness of domain entities (`Order`, `PrepTicket`) or database repositories.
2. **Controller $\rightarrow$ Domain Service**: `KitchenOrderController` acts as a pure coordinator, delegating business logic execution to `KitchenFulfillmentService`.
3. **Dependency Inversion Principle (DIP)**: `KitchenFulfillmentService` depends only on the abstraction `IKitchenRepository`. The concrete `SqlKitchenRepository` implements the interface in the Data Access layer.
