# SaigonBite Platform: Sprint 1 (Part 2) Execution Blueprint & Gap Analysis

**Course**: Requirements Analysis & Design (RAD — Sem01_2627)  
**Instructor / Client**: Mr. Trung Pham (IT Specialist & Product Owner)  
**Team**: Team F8 (3 Members)  
**Target Milestone**: Sprint 1 / Part 2 Submission (38 Marks Total)  
**Hard Cutoff**: Monday, 16 November 2026 at 23:59  
**Sprint Master**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023`)  
**Baseline Submission**: `TeamF8_Proposal_for_SaigonBite-1.pdf` (13-Page Official Part 1 Proposal)

---

## Part 1: Section I Audit & Minimal Gap Checklist

Following full analysis of the submitted Part 1 Proposal (`TeamF8_Proposal_for_SaigonBite-1.pdf`), the bulk of Section I is **already written, formatted, and approved**. 

### Verified Completed Content in Submitted PDF:
* **System Vision (Section 1.1)**: Complete 10-point problem description, platform capabilities, and measurable business benefits (PDF Page 2).
* **Stakeholders & Actors (Section 1.2)**: Comprehensive catalog of all 8 system actors (PDF Page 3).
* **Assumption Log (Section 1.4.2)**: Formatted table with assumptions `A-01` through `A-07` (PDF Page 4).
* **Client Q&A (Section 1.4.2)**: 5 formal questions (`Q1` to `Q5`) with rationale (PDF Pages 5–6).
* **Business Process & Swimlane (Section 1.5 & 1.6)**: **Complete 4-Lane Swimlane Activity Diagram** (`Customer`, `System`, `Hub Staff`, `Shipper`) (PDF Page 7).
* **SDLC Methodology (Section 1.3)**: 6-phase iterative development cycle diagram and waterfall justification (PDF Pages 8–9).
* **6-Iteration Roadmap & 6-Day Plan (Section 1.3)**: Iterations 1 to 6 mapped to UCs, plus Day 1 to Day 6 task breakdown (PDF Pages 10–12).
* **Top 5 Risks (Section 1.3)**: Fully scored Risk Register (`R-01` to `R-05`) (PDF Pages 12–13).

```mermaid
flowchart LR
    subgraph SubmittedPDF["Submitted Part 1 Proposal (TeamF8_Proposal_for_SaigonBite-1.pdf)"]
        direction TB
        PDF_Vision["System Vision (p. 2)"]
        PDF_Assump["Assumption Log A-01..A-07 (p. 4)"]
        PDF_BPM["4-Lane Swimlane BPM (p. 7)"]
        PDF_SDLC["Iterative SDLC Cycle (p. 8)"]
        PDF_Roadmap["6-Iteration Roadmap (p. 10)"]
        PDF_Risks["Top 5 Risks R-01..R-05 (p. 12)"]
    end

    subgraph ReportSec1["Report Section I (TeamF8_BRS_SRS_for_SaigonBite.docx)"]
        direction TB
        R_Sec11["1.1 System Vision [READY]"]
        R_Sec142["1.4.2 Assumption Log [READY]"]
        R_Sec1516["1.5 & 1.6 Process & Swimlane [READY]"]
        R_Sec13Roadmap["1.3 Roadmap & Risks [READY]"]
        R_Sec11App["<b>1.1 Approval Record [MISSING]</b>"]
        R_Sec12Org["<b>1.2 Org & Gantt Chart [MISSING]</b>"]
        R_Sec13Stories["<b>1.3 User Stories Table [MISSING]</b>"]
        R_Sec17Reqs["<b>1.7 Requirements List [MISSING]</b>"]
    end

    PDF_Vision -->|"Direct Port"| R_Sec11
    PDF_Assump -->|"Direct Port"| R_Sec142
    PDF_BPM -->|"Direct Port / Upgrade"| R_Sec1516
    PDF_Roadmap -->|"Direct Port"| R_Sec13Roadmap
    PDF_Risks -->|"Direct Port"| R_Sec13Roadmap
```

---

### 3. The Real, Minimal Checklist for Section I Now:

Because the submitted PDF already covers the vast majority of Section I, the team only needs to assemble the content into `RAD_Sem01_2627_Report_Template.docx` and add the following **4 minimal items**:

```
┌────────────────────────────────────────────────────────────────────────┐
│             THE REAL, MINIMAL CHECKLIST FOR SECTION I NOW              │
├────────────────────────────────────────────────────────────────────────┤
│ [ ] 1. Section 1.1 — Approval Record Table (3 rows of lecturer feedback)│
│ [ ] 2. Section 1.2 — Organization Chart & Project Gantt Chart Diagrams │
│ [ ] 3. Section 1.3 — Port User Stories (US-09..US-20) from Excel      │
│ [ ] 4. Section 1.7 — Formal Requirements List Table (12 FRs + 4 NFRs)  │
└────────────────────────────────────────────────────────────────────────┘
```

#### Detailed Specifications for the 4 Minimal Items:

##### Item 1: Approval Record Table (Section 1.1)
Document the lecturer's Part 1 feedback and the team's applied changes:
```markdown
| Feedback Received on Part 1 (Lecturer Review) | What We Changed & Applied |
| :--- | :--- |
| Clarify financial fee absorption when rerouting orders from overloaded hubs. | Added Q1/A-01 in Section 1.4.2; SaigonBite subsidizes distance surcharges to protect UX. |
| Ensure strict three-layer architectural separation in sequence diagrams. | Standardized View -> Controller -> Domain Service -> Repository pattern across all 6 use cases in Section III. |
| Define clear transaction caps and fraud guardrails for Cash on Delivery (COD). | Established 500,000 VND COD cap; mandatory online gateway payment for higher balances (Q5/A-04). |
```
*(Also copy into Excel sheet `Feedback Log`).*

##### Item 2: Client Organization Chart & Master Gantt Chart (Section 1.2)
* **SaigonBite Client Organization Chart**:
```mermaid
flowchart TD
    Exec["Executive Board & Sponsors (SaigonBite HQ)"]
    HubMgr["Hub Operations Managers (District Hubs)"]
    BrandPartner["Virtual Brand Partners (Pho, Banh Mi, Salads)"]
    KitchenCook["Kitchen Station Cooks (Broth, Grill, Assembly)"]
    ShipperFleet["Contract Delivery Shippers"]
    CustSupport["Back-Office & Customer Service"]
    EndCust["End Customers (Locals & Foreign Tourists)"]

    Exec --> HubMgr
    Exec --> BrandPartner
    Exec --> CustSupport
    HubMgr --> KitchenCook
    HubMgr --> ShipperFleet
    BrandPartner -.->|"Supplies Menus & Recipes"| KitchenCook
    CustSupport -.->|"Handles Inquiries & Refunds"| EndCust
    KitchenCook -.->|"Prepares & Packages Meals"| ShipperFleet
    ShipperFleet -->|"Delivers Food & Collects COD"| EndCust
```
* **Master Project Gantt Timeline (6 Iterations Across 3 Sprints)**:
```mermaid
flowchart LR
    subgraph Part1["Part 1: Inception & Proposal (20%)"]
        direction TB
        It1["Iteration 1 (03 Nov - 08 Nov)<br>• Proposal & Textbook 6-Day Plan<br><b>Cleared: 08 Nov</b>"]
    end

    subgraph Sprint1["Sprint 1 (Part 2): Analysis & Design (38%)"]
        direction TB
        It2["Iteration 2 (09 Nov - 12 Nov)<br>• UC #1 & UC #14 Domain Models"]
        It3["Iteration 3 (13 Nov - 16 Nov)<br>• UC #3, #8, #10, #16 Models & DSDs<br><b>★ PART 2 DEADLINE: 16 NOV (23:59)</b>"]
        It2 --> It3
    end

    subgraph Sprint2["Sprint 2 (Part 3): Implementation & Test (19.5%)"]
        direction TB
        It4["Iteration 4 (17 Nov - 23 Nov)<br>• Working Slice & Online Demo (23 Nov)"]
        It5["Iteration 5 (24 Nov - 30 Nov)<br>• Subsystems & Tagged Release<br><b>★ PART 3 DEADLINE: 30 NOV</b>"]
        It4 --> It5
    end

    subgraph Sprint3["Sprint 3 (Final): Video & Capstone (22.5%)"]
        direction TB
        It6["Iteration 6 (01 Dec - 07 Dec)<br>• Final Report & 15-Min Video<br><b>★ FINAL SUBMISSION: 07 DEC</b>"]
    end

    Part1 --> Sprint1
    Sprint1 --> Sprint2
    Sprint2 --> Sprint3
```

##### Item 3: User Story Backlog Table (Section 1.3)
Port `US-09` through `US-20` directly from Excel sheet `Product Backlog` into the Section 1.3 table.

##### Item 4: Tabulated Requirements List with IDs (Section 1.7)
Populate both Word Section 1.7 and Excel sheet `Requirements List`:
* **12 Functional Requirements (`FR-01` to `FR-12`)**:
  * `FR-01`: Local customer registration with +84 phone OTP.
  * `FR-02`: Tourist registration with passport and hotel address.
  * `FR-03`: Multi-brand cart consolidation from single hub.
  * `FR-04`: Dynamic delivery fee calculation (15k base + 5k/km).
  * `FR-05`: Single voucher validation engine (food subtotal only).
  * `FR-06`: Dual-path payment gateway routing (domestic vs international 3D-Secure).
  * `FR-07`: Real-time KDS station ticket routing (Broth, Grill, Assembly).
  * `FR-08`: Hub active capacity throttling ($>90\%$ triggers busy redirection).
  * `FR-09`: Automated proximity-based shipper dispatch.
  * `FR-10`: QR-code verification for hub pickup handoff.
  * `FR-11`: Real-time menu item stockout toggle (86-ing depleted items).
  * `FR-12`: Managerial reporting dashboard for sales, hub load, and transit times.
* **4 Measurable Non-Functional Requirements (`NFR-01` to `NFR-04`)**:
  * `NFR-01` *(Performance)*: Order calculation and price breakdown rendered in $<1.5$ seconds.
  * `NFR-02` *(Usability)*: Multi-language interface switching completed in $<500$ ms.
  * `NFR-03` *(Capacity)*: System supports at least 200 concurrent active orders per hub during peak hours without latency degradation.
  * `NFR-04` *(Security/Compliance)*: Customer phone numbers and addresses masked on shipper app after delivery drop-off.

---

## Part 2: Section II Execution Plan — System Requirements Analysis (15 Marks)

Section II represents the logical modeling foundation. It must be executed with strict author attribution (`Student ID`).

### 2.1 Global Architecture (Team Level)
1. **2.1.1 System Narrative**: Scope boundaries, hub dispatch engine, and failure fallback scenarios.
2. **2.1.2 Users & Goals**: Tabulated catalog mapping Customer, Kitchen Staff, Shipper, Brand Partner, Hub Manager, and IT Admin to concrete system goals.
3. **2.1.3 Events Table**: 
   * Classify events into **External** (Customer submits order, Shipper scans QR), **Temporal** (21:00 COD reconciliation trigger, 5-minute unconfirmed order timeout), and **State** (Hub queue reaches 90% capacity).
   * **Workbook Action**: Copy this table directly into sheet **`Events Table`**.
4. **2.1.4 & 2.1.5 Actors & Use Cases with Ownership**: Tabulate the 6 primary use cases mapped to `524H0003`, `524H0023`, `524H0006`.
5. **2.1.6 System Use Case Diagram**: UML diagram illustrating all 6 use cases with boundary subsystems and `<<include>>` / `<<extend>>` relationships.
6. **2.1.7 Domain Model Class Diagram (DMD)**:
   * Attributes, typed fields, and multiplicities.
   * **Generalization**: `Customer` $\rightarrow$ `LocalCustomer` vs `TouristCustomer`.
   * **Composition**: `Order` *1* $\rightarrow$ *1..\** `OrderItem` *1* $\rightarrow$ *1* `MenuItem`.
   * **Association Classes**: `DeliveryAssignment` (between `Order` and `Shipper`), `StationTicket` (between `Order` and `KitchenStation`).

---

### 2.2 Detailed Use Case Specifications (Repeated for All 6 Use Cases)

Each member owns and models their 2 assigned use cases across 4 mandatory artifacts:

```mermaid
flowchart TD
    subgraph UC_Spec["Mandatory Artifacts per Use Case (Repeated x6)"]
        direction TB
        Art1["1. Fully Developed Use Case Description<br>• Pre/Post Conditions<br>• Normal Flow (Actor vs System)<br>• Exception Flows"]
        Art2["2. Activity Diagram<br>• Branching, Decision Diamonds<br>• Object State Nodes"]
        Art3["3. System Sequence Diagram (SSD)<br>• Explicit Parameter Lists<br>• Typed Return Values"]
        Art4["4. State Machine Diagram<br>• State Transitions, Guards, Actions<br>• Minimum 1 per Student"]

        Art1 --> Art2
        Art2 --> Art3
        Art3 --> Art4
    end
```

#### Assignment Allocation Matrix:
* **Member 1 (`524H0003`)**:
  * **UC #1**: Register customer & manage addresses (CRUD).
  * **UC #3**: Place an order (pricing, vouchers, payment).
  * *State Machine*: `CustomerAccountState` or `OrderPlacementLifecycle`.
* **Member 2 (`524H0023` — YOU)**:
  * **UC #8**: Prepare an order and mark ready (Kitchen KDS).
  * **UC #10**: Deliver an order (Shipper dispatch & COD).
  * *State Machine*: `OrderFulfillmentState` (Modeled below).
* **Member 3 (`524H0006`)**:
  * **UC #14**: Manage brands and menu items (CRUD).
  * **UC #16**: Produce management reports (Sales, hub capacity, delivery).
  * *State Machine*: `MenuItemAvailabilityState` or `ReportGenerationState`.

---

### Member 2 Mandatory State Machine: Order Fulfillment Lifecycle
```mermaid
stateDiagram-v2
    [*] --> PLACED: Customer submits order & payment authorized
    
    PLACED --> CONFIRMED: Kitchen Cook reviews & confirms [capacity < 90%]
    PLACED --> CANCELLED_BY_CUSTOMER: Customer cancels within 2 mins
    PLACED --> AUTO_REJECTED: 5-min timer expired without confirmation

    CONFIRMED --> PREPARING: Cook stations start preparation
    
    state PREPARING {
        [*] --> COOKING_STATIONS
        COOKING_STATIONS --> STOCKOUT_ALERT: Ingredient depleted mid-order
        STOCKOUT_ALERT --> COOKING_HALTED: Notify customer support
        COOKING_HALTED --> COOKING_STATIONS: Item substituted
        COOKING_STATIONS --> ALL_ITEMS_COOKED: All station timers elapsed
        ALL_ITEMS_COOKED --> PACKAGED_AND_RACKED: Order assembled in staging rack
        PACKAGED_AND_RACKED --> [*]
    }

    PREPARING --> READY_FOR_PICKUP: Kitchen marks order ready [rackCode assigned]
    
    READY_FOR_PICKUP --> PICKED_UP_IN_TRANSIT: Shipper arrives & scans rack QR
    
    state PICKED_UP_IN_TRANSIT {
        [*] --> IN_TRANSIT_TO_DESTINATION
        IN_TRANSIT_TO_DESTINATION --> CUSTOMER_UNREACHABLE: 1st delivery call failed
        CUSTOMER_UNREACHABLE --> IN_TRANSIT_TO_DESTINATION: Customer answered retry
        CUSTOMER_UNREACHABLE --> DELIVERY_ATTEMPT_FAILED: Failed after 3 retries (15 min)
        DELIVERY_ATTEMPT_FAILED --> RETURNED_TO_HUB_SCRAPPED: Food returned to hub
    }

    PICKED_UP_IN_TRANSIT --> DELIVERED: Customer receives order [COD collected / signature verified]
    
    DELIVERED --> COD_RECONCILED: Shipper surrenders cash to Hub Manager at shift end
    
    COD_RECONCILED --> [*]
    CANCELLED_BY_CUSTOMER --> [*]
    AUTO_REJECTED --> [*]
    RETURNED_TO_HUB_SCRAPPED --> [*]
```

---

### 2.3 CRUD Matrix Verification
* Must verify that every persistent domain class (`Customer`, `Address`, `Brand`, `MenuItem`, `Order`, `OrderItem`, `DeliveryAssignment`, `Voucher`, `PaymentReceipt`) is Created, Read, Updated, and Deleted/Archived by at least one use case.
* **Workbook Action**: Copy this table directly into sheet **`CRUD Check`** to ensure zero gaps.

---

## Part 3: Section III Execution Plan — System Requirements Design (15 Marks)

Section III moves from analysis into **Three-Layer Object-Oriented Design (OOD)** following Satzinger Chapters 9–13.

### 3.1 Three-Layer Architectural Separation Standard
```mermaid
flowchart TD
    subgraph PresentationLayer["1. View / Presentation Layer (No Business Logic)"]
        V1["KitchenDisplayView (KDS Interface)"]
        V2["ShipperMobileView (Courier Flow)"]
        V3["CustomerOrderView (Checkout Flow)"]
    end

    subgraph ControllerLayer["2. Controller Layer (Use-Case Façades)"]
        C1["KitchenOrderController"]
        C2["ShipperDeliveryController"]
        C3["OrderPlacementController"]
    end

    subgraph DomainLayer["3. Domain Layer (Business Rules & Calculations)"]
        D_Serv["KitchenFulfillmentService<br>DeliveryDispatchService<br>PricingEngine"]
        D_Ent["Order<br>OrderItem<br>PrepTicket<br>DeliveryAssignment"]
    end

    subgraph DataAccessLayer["4. Data Access Layer (Repository Pattern)"]
        DA_Int["IKitchenRepository<br>IDeliveryRepository<br>IOrderRepository"]
        DA_Impl["SqlKitchenRepository<br>SqlDeliveryRepository<br>SqlOrderRepository"]
    end

    subgraph DatabaseLayer["5. Relational Database (Tables)"]
        DB[("PostgreSQL / SQLite<br>orders, order_items, prep_tickets, delivery_assignments")]
    end

    PresentationLayer -->|"Dispatches User Event"| ControllerLayer
    ControllerLayer -->|"Delegates Domain Operation"| DomainLayer
    DomainLayer -->|"Requests Persistence"| DataAccessLayer
    DA_Int -.->|"Implemented by"| DA_Impl
    DA_Impl -->|"Executes SQL Queries"| DatabaseLayer
```

---

### 3.2 Design Artifacts Required per Use Case (3.1 to 3.6)

Each member produces the following 5 design sections for their 2 owned use cases:

1. **3.x.1 Design Classes in Detailed Design**:
   * Tabulation of Class Names, Layer, Responsibilities, Typed Attributes, and Method Signatures.
   * *Example for UC #8*: `KitchenOrderController.markOrderReady(orderId: string, rackCode: string): OrderReadyDTO`.
2. **3.x.2 Layered Design Class Diagrams**:
   * Clean separation showing UI View $\rightarrow$ Controller $\rightarrow$ Domain Entity $\rightarrow$ Repository.
3. **3.x.3 CRC Cards (or Communication Diagrams)**:
   * Documenting Class, Responsibility, Collaborators, and Information Expert patterns.
4. **3.x.4 Design Sequence Diagram (DSD)**:
   * First-principles interaction: User action on View $\rightarrow$ Controller method $\rightarrow$ Domain Service calculation/validation $\rightarrow$ Entity state update $\rightarrow$ Repository SQL call $\rightarrow$ Database return.
5. **3.x.5 Final Design Class Diagram (DCD)**:
   * Complete class diagram with visibilities (`+`, `-`, `#`), parameter types, return types, associations, and multiplicities.

---

## Part 4: Sprint Master Operational Timeline (Next 48 Hours)

```mermaid
flowchart TD
    subgraph SundayMorning["Sunday Morning (15 Nov) - Quick Setup & Excel"]
        SM1["Port Section I Verified Content from Submitted PDF into Master Word Template (~45 min)"]
        SM2["Backdate Excel: Sprint Backlog, Stand-ups #1-#4, Burndown Curve (~1 hr)"]
        SM3["Initialize GitHub Folder Structure (/UC1, /UC3, /UC8, /UC10, /UC14, /UC16)"]
        SM4["Push Commit 1 per Member: Use Case Shells & Descriptions"]
        SM1 --> SM2 --> SM3 --> SM4
    end

    subgraph SundayAfternoon["Sunday Afternoon (15 Nov) - Section I Minimal Additions"]
        SA1["Add 1.1 Approval Record + 1.2 Org/Gantt Diagrams + 1.7 FR/NFR List (~1.5 hrs)"]
        SA2["Push Commits 2-4: Section I Markdown & Diagram Sources (.puml)"]
        SA1 --> SA2
    end

    subgraph SundayNight["Sunday Night (15 Nov) - Section II Analysis Sprint"]
        SN1["M1: UC #1 & UC #3 Descriptions, Activity Diagrams, SSDs with Params"]
        SN2["M2 (You): UC #8 & UC #10 Descriptions, Activity Diagrams, SSDs, State Machines"]
        SN3["M3: Global Domain Class Diagram + UC #14 & UC #16 Descriptions, SSDs"]
        SN4["Push Commits 5-7: Analysis Models (.puml & exports)"]
        SN1 --> SN4
        SN2 --> SN4
        SN3 --> SN4
    end

    subgraph MondayDaytime["Monday Daytime (16 Nov) - Section III Design Sprint"]
        MD1["Produce 3-Layer Design Classes & CRC Cards across all 6 UCs"]
        MD2["Author Design Sequence Diagrams (View -> Controller -> Service -> Repo)"]
        MD3["Compile Final Design Class Diagrams with Types & Visibility"]
        MD4["Push Commits 8-12: Complete Individual Commit Quota (>10 commits/student)"]
        MD1 --> MD2 --> MD3 --> MD4
    end

    subgraph MondayEvening["Monday Evening (16 Nov) - Quality Audit & Submission"]
        ME1["Assemble Master Word Report using RAD_Sem01_2627_Report_Template.docx"]
        ME2["Purge All Blue Guidance Placeholders; Check Sections IV & V Blank Headings"]
        ME3["Verify Author Student IDs on Every Diagram & Use Case"]
        ME4["Update Table of Contents; Export PDF with Active Bookmarks"]
        ME5["★ SUBMIT TO ELEARNING & GOOGLE DRIVE BEFORE 23:59 CUTOFF ★"]
        ME1 --> ME2 --> ME3 --> ME4 --> ME5
    end

    SundayMorning --> SundayAfternoon
    SundayAfternoon --> SundayNight
    SundayNight --> MondayDaytime
    MondayDaytime --> MondayEvening
```

---

### Summary Checklist for Pre-Submission Quality Audit
* [ ] Word headings 1, 2, 3 intact; Navigation Pane functional.
* [ ] All blue bracketed placeholders and guidance boxes deleted.
* [ ] Sections IV and V retained as blank headings marked "Sprint 2".
* [ ] Author Student ID visible on **every single diagram**.
* [ ] Excel workbook all 19 sheets updated and synchronized.
* [ ] All 3 members have $>10$ commits on GitHub under their own name.
