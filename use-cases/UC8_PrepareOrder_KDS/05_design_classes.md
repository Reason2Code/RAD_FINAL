# Use Case #8: Three-Layer Design Classes

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.3.1)

---

## 1. Architectural Overview
In compliance with Satzinger 7th Edition and course guidelines, the design adheres to a strict **Three-Layer Architecture**:
$$\text{View (Boundary)} \longrightarrow \text{Controller} \longrightarrow \text{Domain Layer (Services \& Entities)} \longrightarrow \text{Data Access Layer (Repositories)}$$

No business logic is permitted within the View layer, and the View layer has zero direct reference to the Data Access Layer.

---

## 2. Layered Class Catalog

### Layer 1: View / Presentation Layer (UI Boundary)
| Class Name | Role / Description | Key Methods / Events |
| :--- | :--- | :--- |
| **`KitchenDisplayView`** | Web/WPF touchscreen interface installed at kitchen stations (Broth, Grill, Assembly). Renders active tickets, prep timers, and audio chimes. | • `displayQueue(tickets: List<PrepTicketDTO>): void`<br>• `onStartPrepClick(ticketId: string): void`<br>• `onMarkCookedClick(ticketId: string): void`<br>• `onReportStockoutClick(itemId: string): void` |
| **`StagingRackScannerView`**| Mobile/handheld laser scanner interface used by Assembly Staff to register bagged orders into physical rack slots. | • `onBagBarcodeScanned(barcode: string): void`<br>• `onRackSlotScanned(rackCode: string): void`<br>• `showConfirmation(orderReadyDTO: OrderReadyDTO): void` |

---

### Layer 2: Controller Layer
| Class Name | Role / Description | Key Methods / Endpoints |
| :--- | :--- | :--- |
| **`KitchenOrderController`** | Acts as the system coordinator (GRASP Controller), receiving input events from KDS touch views and delegating to domain services. | • `getStationQueue(hubId: string, stationId: string): IActionResult`<br>• `startPrep(orderId: string, ticketId: string, staffId: string): IActionResult`<br>• `markCooked(orderId: string, ticketId: string): IActionResult`<br>• `reportStockout(request: StockoutRequestDTO): IActionResult`<br>• `markReady(request: MarkReadyRequestDTO): IActionResult` |

---

### Layer 3: Domain Layer (Business Logic & Entities)
| Class Name | Role / Description | Attributes & Methods |
| :--- | :--- | :--- |
| **`KitchenFulfillmentService`**| Core domain service enforcing kitchen workflow rules: ticket routing, SLA calculations, assembly synchronization, and dispatch trigger. | • `+ getStationOrderQueue(hubId: string, stationId: string): List<PrepTicketDTO>`<br>• `+ startItemPreparation(orderId: string, ticketId: string, staffId: string): boolean`<br>• `+ completeItemPreparation(orderId: string, ticketId: string): boolean`<br>• `+ checkAllItemsCooked(orderId: string): boolean`<br>• `+ markOrderReady(orderId: string, hubId: string, rackCode: string, staffId: string): OrderReadyDTO` |
| **`Order`** | Aggregate root representing the customer order and its current fulfillment lifecycle state. | • `- orderId: string`<br>• `- hubId: string`<br>• `- orderStatus: string`<br>• `- rackCode: string`<br>• `- readyTime: DateTime`<br>• `+ markPreparing(): void`<br>• `+ markReadyForPickup(rackCode: string): void` |
| **`PrepTicket`** | Entity representing a station-specific cooking task for one or more order items. | • `- ticketId: string`<br>• `- orderId: string`<br>• `- stationType: string`<br>• `- ticketStatus: string`<br>• `- startTime: DateTime`<br>• `- readyTime: DateTime`<br>• `+ startPreparation(staffId: string): void`<br>• `+ markCooked(): void` |
| **`PrepTicketDTO`** | Data Transfer Object carrying ticket details to KDS screens without exposing domain entities. | • `ticketId: string`, `dishName: string`, `quantity: int`, `specialInstructions: string`, `elapsedMinutes: int` |
| **`OrderReadyDTO`** | Data Transfer Object returned upon staging completion. | • `orderId: string`, `rackCode: string`, `readyTimestamp: DateTime`, `shipperNotified: boolean` |

---

### Layer 4: Data Access Layer (Persistence)
| Class Name | Role / Description | Key Methods |
| :--- | :--- | :--- |
| **`IKitchenRepository`** | Abstract interface defining persistence operations for kitchen tickets, orders, and staging racks (Dependency Inversion). | • `+ getTicketsByStation(hubId: string, stationId: string): List<PrepTicket>`<br>• `+ getTicketById(ticketId: string): PrepTicket`<br>• `+ getTicketsByOrder(orderId: string): List<PrepTicket>`<br>• `+ updateTicket(ticket: PrepTicket): boolean`<br>• `+ getOrderById(orderId: string): Order`<br>• `+ updateOrder(order: Order): boolean` |
| **`SqlKitchenRepository`**| Concrete repository implementation querying SQL database using Entity Framework Core / Dapper. | Implements all methods of `IKitchenRepository`. |
