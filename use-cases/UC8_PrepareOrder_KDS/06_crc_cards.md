# Use Case #8: Class-Responsibility-Collaboration (CRC) Cards

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section III (3.3.3)

---

## 1. Object-Oriented Design (CRC Cards)
CRC Cards document the architectural coupling, high cohesion, and Information Expert pattern for Use Case #8:

---

### CRC Card 1: `KitchenDisplayView` (Boundary Layer)
| Class: **`KitchenDisplayView`** | Superclass: `UserControl / View` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Render active station tickets sorted by priority and elapsed time. | `KitchenOrderController` |
| 2. Capture cook touch gestures (`Start Prep`, `Mark Cooked`, `Report Stockout`). | `PrepTicketDTO` |
| 3. Play audible alerts when new tickets arrive or assembly is ready. | |
| 4. Display color-coded timer warnings (Yellow at 10m, Red at 15m). | |

---

### CRC Card 2: `KitchenOrderController` (Controller Layer)
| Class: **`KitchenOrderController`** | Superclass: `ControllerBase` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Receive HTTP/WebSocket action requests from KDS touch views. | `KitchenDisplayView` |
| 2. Validate input parameters (e.g. non-null `ticketId`, valid `rackCode`). | `KitchenFulfillmentService` |
| 3. Delegate business workflow execution to domain fulfillment service. | `PrepTicketDTO` |
| 4. Return formatted HTTP response DTOs or error alerts to views. | `OrderReadyDTO` |

---

### CRC Card 3: `KitchenFulfillmentService` (Domain Service Layer)
| Class: **`KitchenFulfillmentService`** | Superclass: `None (Domain Service)` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Coordinate ticket lifecycle state changes across kitchen stations. | `IKitchenRepository` |
| 2. Check if all parallel station tickets for an order are cooked (`checkAllItemsCooked`). | `Order` |
| 3. Assign physical staging rack slots to consolidated orders. | `PrepTicket` |
| 4. Update order state to `READY_FOR_PICKUP` and publish dispatch event. | `IDispatchEventPublisher` |
| 5. Trigger ingredient stockout deactivation across virtual brand catalogs. | `ICatalogRepository` |

---

### CRC Card 4: `Order` (Domain Entity Layer)
| Class: **`Order`** | Superclass: `Entity` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Maintain order identity (`orderId`), hub context (`hubId`), and overall fulfillment state. | `PrepTicket` |
| 2. Transition state from `CONFIRMED` $\rightarrow$ `PREPARING` when cooking starts. | `OrderItem` |
| 3. Transition state from `PREPARING` $\rightarrow$ `READY_FOR_PICKUP` upon staging. | |
| 4. Record staging rack slot (`rackCode`) and fulfillment completion timestamp (`readyTime`). | |

---

### CRC Card 5: `PrepTicket` (Domain Entity Layer)
| Class: **`PrepTicket`** | Superclass: `Entity` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Track preparation of a specific station dish (`ticketId`, `stationType`). | `Order` |
| 2. Record cook identity (`staffId`) and cooking start timestamp (`startTime`). | `StationCook` |
| 3. Transition status from `PENDING` $\rightarrow$ `IN_PREPARATION` $\rightarrow$ `COOKED`. | |
| 4. Compute elapsed preparation duration to detect kitchen bottlenecks. | |

---

### CRC Card 6: `IKitchenRepository` (Data Access Contract Layer)
| Class: **`IKitchenRepository`** | Superclass: `Interface` |
| :--- | :--- |
| **Responsibilities** | **Collaborators** |
| 1. Query active prep tickets for a specified hub and station. | `PrepTicket` |
| 2. Retrieve order entity by ID with its associated station tickets. | `Order` |
| 3. Persist updated ticket states and timestamps to the relational database. | `SqlKitchenRepository` |
| 4. Persist updated order fulfillment state and assigned rack code. | |
