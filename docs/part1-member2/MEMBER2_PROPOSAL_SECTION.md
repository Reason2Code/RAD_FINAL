# Section 2: SDLC Methodology, Roadmap, Schedule & Risk Management

**Contributing Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Student ID**: `[Insert Student ID]`  
**Student Name**: `[Insert Student Name]`  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Deliverable**: Part 1 (Project Proposal — 20%)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627) | Mr. Trung Pham  

---

## 2.1 Chosen SDLC Approach and Justification

### 2.1.1 Selected Methodology: Iterative Unified Process (Iterative UP / Agile Scrum Hybrid)
To engineer the SaigonBite Online Food Delivery Hub Platform (OFDH), the project adopts an **Iterative and Incremental Software Development Lifecycle (SDLC)**, drawing on the **Unified Process (UP)** discipline and time-boxed sprint structures from **Agile Scrum**. This approach strictly reflects the pedagogical model taught in Chapter 1 of *Systems Analysis and Design in a Changing World* (Satzinger, Jackson, & Burd), specifically mirroring the 6-iteration framework of the RMO Tradeshow System.

Instead of deferring coding and testing until a protracted analysis and design phase concludes (as in traditional Waterfall), the SaigonBite system is developed across **six incremental iterations**. Within each iteration, the cross-functional team completes a full mini-cycle across the core SDLC disciplines:

```mermaid
flowchart TD
    classDef step fill:#1e293b,stroke:#3b82f6,stroke-width:1.5px,color:#f8fafc;
    classDef test fill:#064e3b,stroke:#10b981,stroke-width:1.5px,color:#f8fafc;
    classDef review fill:#78350f,stroke:#f59e0b,stroke-width:1.5px,color:#f8fafc;

    A["1. Requirements Discovery<br>(User Stories & Acceptance Criteria)"]:::step --> B["2. Analysis Modeling<br>(Activity Diagrams & System Sequence Diagrams)"]:::step
    B --> C["3. 3-Layer Design<br>(Design Class Diagrams, CRC Cards & Sequence Diagrams)"]:::step
    C --> D["4. Implementation<br>(UI Wireframes, Controllers, Domain & Data Access)"]:::step
    D --> E["5. Verification & Testing<br>(Automated Post-Condition Unit Tests)"]:::test
    E --> F["6. Working Increment Review<br>(Working Software Demo & Sprint Retrospective)"]:::review
    F -.->|"Continuous Feedback to Next Sprint"| A
```

### 2.1.2 Methodological Justification for SaigonBite Cloud Kitchens
The choice of an iterative UP lifecycle is governed by the operating characteristics of SaigonBite's multi-brand cloud-kitchen business model in Ho Chi Minh City:

1. **Minimizing Costly Late Rework**:
   In a predictive Waterfall model, testing happens only at the very end of the project. If design flaws or misunderstood requirements are discovered late, backtracking requires expensive and time-consuming rework across documents and code. An iterative approach validates functionality at the end of every sprint while changes are still small and manageable.

2. **Synchronizing SaigonBite's Complex Actors**:
   SaigonBite relies on the tight operational coordination of three distinct actor groups: Customers, Kitchen Hub Staff, and Shippers. Developing iteratively allows our team to model, build, and verify the customer ordering slice first, and then integrate it cleanly with kitchen fulfillment and shipper delivery in subsequent sprints.

3. **Early Operational Risk Mitigation**:
   High-risk features—such as peak-hour kitchen capacity limits, order status transitions, and cash-on-delivery reconciliation—are tackled and tested early in their dedicated iterations rather than deferred to system deployment.

4. **Clear Ownership Across Team Sprints**:
   By structuring each iteration around a distinct use case vertical slice, each team member takes full ownership of their assigned components from analysis to code, enabling unblocked parallel progress and transparent individual accountability.

---

## 2.2 Six-Iteration Project Roadmap (6 Selected Use Cases)

Per the course specification for a 3-student team (*"Each student selects exactly 2 main use cases: a team of 3 has 6"*), our team focuses on **exactly 6 primary use cases**. The project organizes these 6 use cases into **six cohesive iterations**, creating a direct **1-to-1 relationship** between iterations and verified use case vertical slices:

```mermaid
flowchart TD
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#ffffff;

    subgraph Pipeline ["Sequential 6-Iteration Delivery Pipeline"]
        direction TB

        IT1["<b>Iteration 1: Customer Onboarding (UC #1)</b><br>• Lead: Member 1<br>• Phone OTP & Tourist Passport<br>• Customer & Address Tables"]:::m1
        
        IT2["<b>Iteration 2: Catalog & Menus (UC #14)</b><br>• Lead: Member 3<br>• Brand & Menu Catalog CRUD<br>• Real-Time Stockout Toggles"]:::m3

        IT3["<b>Iteration 3: Ordering & Pricing (UC #3)</b><br>• Lead: Member 1<br>• Multi-Brand Cart & Delivery Fee<br>• Voucher Engine & Order Tables"]:::m1

        IT4["<b>Iteration 4: Kitchen Fulfillment (UC #8)</b><br>• Lead: Member 2 (YOU)<br>• Active Capacity Throttling<br>• Priority KDS & Station Sync"]:::m2

        IT5["<b>Iteration 5: Shipper Dispatch (UC #10)</b><br>• Lead: Member 2 (YOU)<br>• GPS Routing & Auto-Dispatch<br>• COD Shift Reconciliation Ledger"]:::m2

        IT6["<b>Iteration 6: Analytics & Hardening (UC #16)</b><br>• Lead: Member 3<br>• Executive Performance Reports<br>• Final Integration & v1.0.0 Tag"]:::m3
    end

    IT1 -->|"Customer Profile"| IT3
    IT2 -->|"Active Menus"| IT3
    IT3 -->|"Order Placed"| IT4
    IT4 -->|"Order Ready"| IT5
    IT5 -->|"Delivery Logs"| IT6
```

### Roadmap Table (Workbook Layout)
*(Directly aligned with [`RAD_Sem01_2627_Team_Workbook_Template.xlsx`](file:///d:/COLLEGE/PTYC/final/assigment_sources/RAD_Sem01_2627_Team_Workbook_Template.xlsx), sheet: `Iteration Plan`)*

| Iteration | Goal | User stories / use cases | Deliverables | Start | End | Status | Lecturer comment |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Iteration 1** | Inception, Environment Setup & Customer Onboarding | **UC #1**: Register customer (local or tourist) and manage addresses (CRUD)<br>*(US-01 — Lead: Member 1)* | • Customer & Address database schema tables (DDL) and sample test records<br>• Customer & Address domain entities and Controller API<br>• Customer registration UI (Local phone OTP & Tourist passport/hotel)<br>• Automated test suite for dual registration (phone regex & passport) | Week 1 (Day 1) | Week 1 (Day 6) | Completed | *(Lecturer feedback)* |
| **Iteration 2** | Virtual Brand Catalog & Menu Management | **UC #14**: Manage brands and menu items (CRUD)<br>*(US-02 — Lead: Member 3)* | • Virtual Brand, Menu, and MenuItem database tables (DDL) & catalog seed records<br>• Brand, Menu, and MenuItem domain entities & DCDs<br>• Admin CRUD catalog management UI<br>• Automated test suite for menu item creation, updates, and soft deletes | Week 2 | Week 3 | Planned | *(Lecturer feedback)* |
| **Iteration 3** | Pricing Engine, Vouchers & Order Placement | **UC #3**: Place an order (pricing, voucher deduction, payment selection)<br>*(US-03 — Lead: Member 1)* | • Order, OrderItem, and Voucher database tables (DDL)<br>• Cart and Pricing calculation domain services & voucher rule engine<br>• Multi-brand order placement UI with transparent price breakdown<br>• Automated post-condition test cases for pricing arithmetic and voucher bounds | Week 4 | Week 5 | Planned | *(Lecturer feedback)* |
| **Iteration 4** | Kitchen Operations, Hub Throttling & Order Prep | **UC #8**: Prepare an order and mark it ready<br>*(US-04 — Lead: Member 2 / YOU)* | • Kitchen ticket queue & Hub capacity tracking database tables<br>• Kitchen Display System (KDS) presentation view<br>• Active order queue controller and kitchen capacity throttling guardrail<br>• Automated test suite verifying kitchen state transitions (CONFIRMED $\rightarrow$ PREPARING $\rightarrow$ READY) | Week 6 | Week 7 | Planned | *(Lecturer feedback)* |
| **Iteration 5** | Shipper Dispatch, Delivery Flow & Cash Handling | **UC #10**: Deliver an order (pickup, deliver, confirm cash or report failure)<br>*(US-05 — Lead: Member 2 / YOU)* | • Delivery tracking & Shipper COD cash ledger database tables<br>• Shipper mobile UI flow (pickup, transit, cash collection, delivery)<br>• Delivery state machine transitions: READY $\rightarrow$ DELIVERING $\rightarrow$ DELIVERED / FAILED_DELIVERY<br>• Automated test suite for delivery completion & failure fallback | Week 8 | Week 9 | Planned | *(Lecturer feedback)* |
| **Iteration 6** | Management Reports, Integration & Deployment | **UC #16**: Produce management reports (sales, hub workload, delivery performance)<br>*(US-06 — Lead: Member 3)* | • Consolidated database schema (DDL), relational foreign keys & reporting SQL views<br>• Managerial reporting dashboard presentation UI<br>• Complete system package diagram and end-to-end integration<br>• Tagged GitHub release `v1.0.0` and deployment demo instructions | Week 10 | Week 11 | Planned | *(Lecturer feedback)* |

---

## 2.3 Detailed Day-by-Day Plan for Iteration 1 (Textbook 6-Day Approach)

```mermaid
flowchart TB
    classDef dayBox fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef testBox fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ffffff;
    classDef releaseBox fill:#78350f,stroke:#f59e0b,stroke-width:2px,color:#ffffff;

    subgraph TopRow ["Phase 1: Inception, Analysis and Design (Days 1 to 3)"]
        direction LR
        D1["Day 1: Inception and Setup<br>• M1: Local vs. Tourist Rules<br>• M2: 3-Layer Project Scaffold<br>• M3: Sprint WBS and Backlog"]:::dayBox
        --> D2["Day 2: UC 1 Analysis<br>• M1: Fully Developed UC 1 Specs<br>• M2: Dual-Path Activity Diag.<br>• M3: System Sequence Diag (SSD)"]:::dayBox
        --> D3["Day 3: 3-Layer Design<br>• M1: Figma Registration UI<br>• M2: CRC Cards and 3-Layer DSD<br>• M3: Customer/Address DDL Design"]:::dayBox
    end

    subgraph BottomRow2 ["Phase 2: Construction, Testing and Review (Days 4 to 6)"]
        direction LR
        D4["Day 4: Implementation<br>• M1: UI Views and Controller<br>• M2: Domain Validation Service<br>• M3: CustomerRepository SQL"]:::dayBox
        --> D5["Day 5: Verification (Pytest)<br>• M1: Post-Condition Test Specs<br>• M2: Automated Pytest Suites<br>• M3: Database Relational Tests"]:::testBox
        --> D6["Day 6: Subsystem Demo<br>• M1: Live UC 1 Working Demo<br>• M2: Sprint Retrospective Log<br>• M3: Tagged Release (v0.1.0-it1)"]:::releaseBox
    end

    TopRow ==> BottomRow2
```

### Day-by-Day Plan Table (Workbook Layout)
*(Directly aligned with [`RAD_Sem01_2627_Team_Workbook_Template.xlsx`](file:///d:/COLLEGE/PTYC/final/assigment_sources/RAD_Sem01_2627_Team_Workbook_Template.xlsx), sheet: `Iteration Plan`)*

| Day | Task | Who (student IDs) | Output | Date | Done? | Notes | Lecturer comment |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Day 1** | Inception, environment setup, 3-layer scaffold & customer onboarding domain rules | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | 3-Layer directory structure, sprint WBS task backlog, order state enums, onboarding validation rules | Day 1 | Yes | Architectural foundation & sprint backlog established (no premature DB schema) | |
| **Day 2** | Requirements analysis, use case elaboration, and SSD modeling for UC #1 | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | Fully developed UC #1 description, onboarding Activity Diagram, System Sequence Diagram (SSD) | Day 2 | Yes | Dual-path onboarding (Local Phone vs. Tourist Passport) | |
| **Day 3** | 3-Layer architectural design, CRC cards, and relational database schema design | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | Figma wireframes, CRC cards, Design Sequence Diagram (DSD), Customer & Address relational DDL schema | Day 3 | Yes | Relational database schema designed after information requirements are set (Satzinger Ch. 1 Task II-2) | |
| **Day 4** | Vertical slice implementation across 3 layers and database physical tables | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | Registration UI templates, CustomerController, Customer & Address domain entities, CustomerRepository & SQLite tables with mock seeds | Day 4 | Yes | Clean source code adhering to 3-layer architecture with SQLite persistence | |
| **Day 5** | Verification & automated post-condition testing | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | Automated `pytest` suites (`test_customer.py`), database relational integrity tests, test execution logs | Day 5 | Yes | 100% test pass rate on post-conditions | |
| **Day 6** | Subsystem integration, working slice demo, and sprint retrospective | 524H0003 (M1), 524H0023 (M2), 524H0006 (M3) | Live registration demo, sprint review log, tagged Git milestone commit (v0.1.0-it1), Iteration 1 packaging | Day 6 | Yes | Retrospective completed; working increment verified; ready for Iteration 2 | |

---

## 2.4 Top 5 Project Risks and Mitigation Strategies

```mermaid
flowchart TD
    classDef check fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef throttle fill:#7c2d12,stroke:#ef4444,stroke-width:2px,color:#ffffff;
    classDef ok fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ffffff;

    A["Customer Submits Order (UC #3)"] --> B{"Check Active Tickets<br>at Assigned Hub"}:::check
    
    B -->|"Active Tickets ≥ 20<br>(Capacity 100%)"| C["AUTO-PAUSE INTAKE<br>Flag Hub as Busy"]:::throttle
    C --> D["Trigger Smart Routing Algorithm:<br>1. Identify adjacent hub (e.g. District 3)<br>2. Offer customer 'Quiet-Hub Discount'<br>3. Reroute order ticket"]:::throttle
    
    B -->|"Active Tickets < 20<br>(Capacity Available)"| E["CONFIRM ORDER<br>Transmit to KDS Queue (UC #8)"]:::ok
```

```mermaid
flowchart TD
    classDef step fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef decision fill:#78350f,stroke:#f59e0b,stroke-width:2px,color:#ffffff;
    classDef success fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ffffff;
    classDef fail fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#ffffff;

    S1["Shipper Arrives at Destination Address"]:::step --> S2{"Customer Answers<br>Phone / Door?"}:::decision
    
    S2 -->|"Yes"| S3{"Payment Method"}:::decision
    S3 -->|"Online Paid"| S4["Hand over food parcel<br>Mark Order DELIVERED"]:::success
    S3 -->|"Cash on Delivery (COD)"| S5["Collect cash in VND<br>Update Shipper Digital Shift Ledger<br>Mark Order DELIVERED"]:::success

    S2 -->|"No Response"| E1["Trigger 3-Call / 10-Minute Protocol:<br>1. Log 3 call attempts in driver app<br>2. Start 10-minute geofenced countdown"]:::step
    E1 --> E2{"Customer Appears<br>Before Timer Expires?"}:::decision
    E2 -->|"Yes"| S3
    E2 -->|"No"| E3["Capture Geo-Tagged Photo<br>Transition Order to FAILED_DELIVERY<br>Return parcel to Hub Depot"]:::fail
```

| Risk ID | Category | Risk Description | Severity | Concrete Mitigation Strategy | Owner |
| :---: | :--- | :--- | :---: | :--- | :---: |
| **RSK-01** | **Operational Fulfillment** | **Peak-Hour Kitchen Overload & Station Bottlenecks**<br>During lunch and dinner rushes, hubs exceed their active cooking capacity, causing prolonged customer wait times and food degradation. | **HIGH** | **1. Automated Capacity Throttling**: Hub stops accepting new orders when active ticket count reaches max threshold.<br>**2. Dynamic Re-routing & Quiet-Hub Discounts**: System suggests alternative nearby hubs with excess capacity.<br>**3. Tested in Iteration 4 (UC #8)**. | **Member 2** |
| **RSK-02** | **Technical Fulfillment** | **Multi-Brand Synchronization Delays within Single Hub**<br>Orders containing dishes from different virtual brands finish at different times, causing food to go cold at the packing station. | **HIGH** | **1. Synchronized Station Sub-Ticketing**: Kitchen Display System prompts staggered start times based on preparation duration.<br>**2. Unified Packing Validation**: Order status transitions to `READY` only when all sub-tickets are scanned into the master bag in UC #8. | **Member 2** |
| **RSK-03** | **Fulfillment / Financial** | **Shipper Exceptions & COD Cash Reconciliation Discrepancies**<br>Shippers encounter unreachable customers, wrong hotel addresses, or experience cash discrepancies during end-of-shift COD handover. | **HIGH** | **1. Enforced `FAILED_DELIVERY` Protocol**: Strict 3-call rule and 10-minute timeout before order transitions to failed delivery.<br>**2. Digital COD Shift Ledger**: System maintains running cash totals collected by shipper, requiring hub manager sign-off prior to shift close (UC #10). | **Member 2** |
| **RSK-04** | **Functional / UX** | **Foreign Tourist Onboarding & Payment Decline**<br>Tourists lack Vietnamese phone numbers (+84), cannot read Vietnamese menus, and experience international card gateway declines. | **MEDIUM** | **1. Dual Registration Schema**: Dedicated passport & email onboarding path in UC #1.<br>**2. Multi-Payment Fallbacks**: Option to pay Cash-on-Delivery (COD) in VND upon hotel arrival.<br>**3. Bilingual Menu Catalogs**: English language toggle supported in UC #14. | **Member 1** & **Member 3** |
| **RSK-05** | **Process / SDLC** | **Database Schema Drift & Integration Deadlocks**<br>Three team members developing in parallel introduce conflicting database field names, foreign keys, or order state definitions. | **HIGH** | **1. Additive Schema Migrations**: Tables evolve incrementally with non-breaking defaults per use case.<br>**2. Centralized Order State Enum**: Shared lifecycle states (`PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED`).<br>**3. Automated Regression Guardrail**: Full test suite runs continuously across all 3 members. | **Member 2** & **Member 3** |
