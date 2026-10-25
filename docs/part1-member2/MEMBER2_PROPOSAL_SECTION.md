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
    classDef step fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#f8fafc;
    classDef test fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#f8fafc;
    classDef review fill:#78350f,stroke:#f59e0b,stroke-width:2px,color:#f8fafc;

    A["1. Requirements Discovery<br>(User Stories & Client Q&A)"]:::step --> B["2. Analysis Modeling<br>(Activity Diagrams & SSDs)"]:::step
    B --> C["3. 3-Layer Design<br>(DCDs, CRC Cards & DSDs)"]:::step
    C --> D["4. Construction & UI<br>(Figma, Controllers & Domain)"]:::step
    D --> E["5. Verification & Testing<br>(Pytest Post-Condition Suites)"]:::test
    E --> F["6. Working Increment Review<br>(Demo, Retrospective & Release)"]:::review
    F -.->|"Feedback Loop to Next Iteration"| A
```

```mermaid
flowchart TB
    subgraph WF ["WATERFALL MODEL: High Risk, Late Integration"]
        direction LR
        W1["All Requirements<br>(Month 1)"] --> W2["All Architecture<br>(Month 2)"]
        W2 --> W3["All Coding<br>(Month 3)"]
        W3 --> W4["Late Testing & Integration<br>(Month 4 — Crisis Zone)"]
        classDef wfStyle fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2;
        class W1,W2,W3,W4 wfStyle;
    end

    subgraph IT ["ITERATIVE UP: Low Risk, Continuous Verification"]
        direction TB
        subgraph Sprints ["6 Parallel / Incremental Sprints"]
            direction LR
            I1["It. 1: Customer (UC 1)"] --> I2["It. 2: Catalog (UC 14)"]
            I2 --> I3["It. 3: Ordering (UC 3)"]
            I3 --> I4["It. 4: Kitchen (UC 8)"]
            I4 --> I5["It. 5: Shipper (UC 10)"]
            I5 --> I6["It. 6: Reports (UC 16)"]
        end
        classDef itStyle fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#f0fdf4;
        class I1,I2,I3,I4,I5,I6 itStyle;
    end
```

### 2.1.2 Methodological Justification for SaigonBite Cloud Kitchens
The choice of an iterative UP lifecycle is governed by the operating characteristics of SaigonBite's multi-brand cloud-kitchen business model in Ho Chi Minh City:

1. **High Interdependence Across Distinct Physical Actors**:
   SaigonBite's operational integrity depends on the real-time handoff of orders across three physically separated groups: Customers, Kitchen Staff operating multiple virtual brands within shared hubs, and independent Shippers. A linear Waterfall approach would risk discovering interface mismatches (such as kitchen ticket timing vs. shipper arrival) only at the end of the project. Iterative delivery allows early use cases (customer ordering in Iteration 3) to be immediately connected to kitchen preparation queues (Iteration 4) and dispatch routing (Iteration 5) in manageable, verified increments.

2. **Early Elimination of High-Risk Operational Bottlenecks**:
   Cloud kitchens face sharp demand peaks during lunch and dinner hours. Kitchen capacity throttling, in-flight ingredient stockouts, and cash-on-delivery reconciliation are critical operational failure points. The iterative model ensures these high-risk mechanisms are modeled, implemented, and verified through automated test suites in Iterations 4 and 5, giving the team time to refine algorithms before final release.

3. **Protection of Independent Vertical-Slice Accountability**:
   To satisfy the course's strict individual contribution grading criteria (requiring $>10$ meaningful GitHub commits per student and distinct use case ownership), the architecture must avoid cross-member development blockages. By establishing shared Day-1 foundational contracts (relational DDL schema and standardized order state enums), each member works independently and in parallel on their assigned vertical slices:
   * **Member 1 (Customer Experience Lead)**: UC #1 (Customer Onboarding) & UC #3 (Place Order);
   * **Member 2 (Fulfillment Operations Lead)**: UC #8 (Kitchen Order Prep) & UC #10 (Delivery Flow);
   * **Member 3 (Back-Office & Data Lead)**: UC #14 (Brand & Menu Catalog) & UC #16 (Management Reports).

---

## 2.2 Six-Iteration Project Roadmap (6 Selected Use Cases)

Per the course specification for a 3-student team (*"Each student selects exactly 2 main use cases: a team of 3 has 6"*), our team focuses on **exactly 6 primary use cases**. The project organizes these 6 use cases into **six cohesive iterations**, creating a direct **1-to-1 relationship** between iterations and verified use case vertical slices:

```mermaid
flowchart TD
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#ffffff;
    classDef contract fill:#1e293b,stroke:#94a3b8,stroke-dasharray: 5 5,stroke-width:2px,color:#f8fafc;

    subgraph Baseline ["Shared Day-1 Foundation Contracts"]
        C1["Relational Schema DDL: 01_init_schema.sql<br>Lifecycle Enums: PLACED → CONFIRMED → PREPARING → READY → DELIVERING → DELIVERED"]:::contract
    end

    subgraph Pipeline ["Sequential 6-Iteration Delivery Pipeline"]
        direction TB

        IT1["Iteration 1: Customer Onboarding (UC #1)<br>• Lead: Member 1<br>• Local Phone OTP & Tourist Passport Registration<br>• Address CRUD & Default Geocoding"]:::m1
        
        IT2["Iteration 2: Catalog & Menus (UC #14)<br>• Lead: Member 3<br>• Multi-Brand Cloud Kitchen Catalog CRUD<br>• Dish Options, Pricing & Real-Time Availability"]:::m3

        IT3["Iteration 3: Ordering & Pricing (UC #3)<br>• Lead: Member 1<br>• Multi-Brand Cart Calculation & Delivery Tier Fee<br>• Single-Voucher Deduction & Order Creation (PLACED)"]:::m1

        IT4["Iteration 4: Kitchen Fulfillment (UC #8)<br>• Lead: Member 2 (YOU)<br>• Active Capacity Throttling & Priority KDS Display<br>• Multi-Station Sync & Status Transition (READY)"]:::m2

        IT5["Iteration 5: Shipper Delivery (UC #10)<br>• Lead: Member 2 (YOU)<br>• Shipper Pickup, GPS Dispatch & Transit Navigation<br>• Cash-on-Delivery (COD) Reconciliation & FAILED_DELIVERY"]:::m2

        IT6["Iteration 6: Analytics & Hardening (UC #16)<br>• Lead: Member 3<br>• Managerial Reports (Sales, Hub Capacity & Shipper Times)<br>• Cross-Subsystem Integration & GitHub Release v1.0.0"]:::m3
    end

    Baseline --> IT1
    IT1 -->|"Customer Profile & Address"| IT3
    IT2 -->|"Active Menus & Dishes"| IT3
    IT3 -->|"Order Placed (PLACED)"| IT4
    IT4 -->|"Order Ready (READY)"| IT5
    IT5 -->|"Delivery Completion Logs"| IT6
```

| Iteration | Target Use Case & Focus | User Story Mapped | Milestone Deliverables | Lead Member |
| :---: | :--- | :--- | :--- | :---: |
| **Iteration 1**<br>*(6-Day Sprint)* | **Inception & Customer Onboarding**<br>**UC #1**: Register customer (local or tourist) and manage addresses (CRUD) | **US-01**: As a customer (local resident or foreign tourist), I want to create an account and manage delivery addresses so that I can order food quickly. | • Day-1 DDL schema script (`01_init_schema.sql`).<br>• Initial HCMC mock seed data (`02_seed_saigonbite_data.sql`).<br>• Customer & Address domain entities & controllers.<br>• Automated test suite for dual registration (phone regex & passport). | **Member 1** (Lead)<br>Member 2<br>Member 3 |
| **Iteration 2** | **Catalog & Menu Management**<br>**UC #14**: Manage brands and menu items (CRUD) | **US-02**: As a hub administrator, I want to create virtual brands and maintain menu catalogs with pricing so that hubs can offer diverse cuisines online. | • Brand, Menu, and MenuItem domain entities & DCDs.<br>• Admin CRUD catalog management interface.<br>• Multi-brand menu availability data mapping.<br>• Automated test suite for menu item creation, updates, and soft deletes. | **Member 3** (Lead)<br>Member 1<br>Member 2 |
| **Iteration 3** | **Pricing Engine & Order Placement**<br>**UC #3**: Place an order (pricing, voucher deduction, payment selection) | **US-03**: As a customer, I want to build a multi-brand cart, apply a valid voucher, and view the transparent price breakdown before confirming my order. | • Cart and Pricing calculation domain services.<br>• Single-voucher deduction rule validation engine.<br>• Order placement UI with transparent price breakdown.<br>• Initial `Order` entity generation with status `PLACED`.<br>• Automated post-condition test cases for pricing arithmetic. | **Member 1** (Lead)<br>Member 3 |
| **Iteration 4** | **Kitchen Operations & Throttling**<br>**UC #8**: Prepare an order and mark it ready | **US-04**: As kitchen staff, I want to view active cooking tickets in priority order and mark them ready, while the hub automatically throttles incoming orders when capacity is full. | • Kitchen Display System (KDS) presentation view.<br>• Active order queue controller and kitchen capacity throttling guardrail.<br>• Order status transitions: `PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY`.<br>• Automated test suite verifying kitchen state transitions and capacity limits. | **Member 2** (Lead)<br>Member 1 |
| **Iteration 5** | **Shipper Dispatch & Delivery Flow**<br>**UC #10**: Deliver an order (pickup, deliver, confirm cash or report failure) | **US-05**: As a shipper, I want to pick up ready orders, navigate to the delivery address, collect cash for COD orders, or record a failed delivery reason. | • Shipper mobile UI flow (pickup, transit, cash collection, delivery).<br>• Delivery state machine transitions: `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED` / `FAILED_DELIVERY`.<br>• Cash-on-Delivery shift reconciliation service.<br>• Automated test suite for delivery completion & failure fallback. | **Member 2** (Lead)<br>Member 1<br>Member 3 |
| **Iteration 6** | **Management Reports & Deployment**<br>**UC #16**: Produce management reports (sales, hub workload, delivery performance) | **US-06**: As general manager, I want aggregated reports on sales revenue, hub capacity bottlenecks, and delivery times to optimize operations across Ho Chi Minh City. | • Managerial reporting dashboard and SQL aggregation queries.<br>• Complete system package diagram and subsystem integration.<br>• End-to-end regression test suite across all 6 use cases.<br>• Tagged GitHub release `v1.0.0` and final deployment runbook. | **Member 3** (Lead)<br>Member 2<br>Member 1 |

---

## 2.3 Detailed Day-by-Day Plan for Iteration 1 (Textbook 6-Day Approach)

Following the pedagogical model of Chapter 1 of *Systems Analysis and Design in a Changing World*, Iteration 1 is planned as a focused **six-day sprint** (Day 1 through Day 6). The sprint implements the platform's architectural foundation and a verified customer onboarding vertical slice (UC #1).

```mermaid
flowchart TD
    classDef dayBox fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef converge fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ffffff;

    D1["Day 1: Inception & Environment<br>• M1: Local/Tourist Validation Rules<br>• M2: 3-Layer Structure & Order State Enum<br>• M3: SQL DDL Schema & HCMC Mock Seeds"]:::dayBox --> D2["Day 2: Requirements Analysis<br>• M1: Fully Developed UC #1 & SSD<br>• M2: Dual-Path Onboarding Activity Diagram<br>• M3: Domain Model Class Diagram & CRUD Matrix"]:::dayBox

    D2 --> D3["Day 3: 3-Layer Architectural Design<br>• M1: Figma Wireframes & CRC Cards<br>• M2: Design Sequence Diagram (DSD)<br>• M3: 3-Layer Design Class Diagram (DCD)"]:::dayBox

    D3 --> D4["Day 4: Vertical Slice Implementation<br>• M1: Presentation UI Templates & Controller<br>• M2: Domain Entities & Validation Services<br>• M3: Parameterized Repositories & SQL Layer"]:::dayBox

    D4 --> D5["Day 5: Verification & Automated Testing<br>• M1: Post-Condition Test Specification<br>• M2: Automated Pytest Suites (test_customer)<br>• M3: Database Relational Integrity Tests"]:::dayBox

    D5 --> D6["Day 6: Subsystem Integration & Review<br>• M1: Live Customer Registration Demo<br>• M2: Sprint Retrospective & Git Tagging<br>• M3: Final Schema Audit & Proposal Appendix"]:::converge
```

```mermaid
sequenceDiagram
    autonumber
    actor Customer as Customer (Local/Tourist)
    participant View as RegisterView (Presentation)
    participant Ctrl as CustomerController (Controller)
    participant Svc as CustomerRegistrationService (Domain)
    participant Repo as CustomerRepository (Data Access)
    participant DB as SQLite / MySQL Database (Persistence)

    Customer ->> View: Enters phone/passport, name & address
    View ->> Ctrl: postRegisterCustomer(requestData)
    Ctrl ->> Svc: registerCustomer(name, phone, passport, addressData)
    
    critical Validation Checks
        Svc ->> Svc: validatePhoneRegexOrPassport()
        Svc ->> Repo: checkExistingPhone(phone)
        Repo ->> DB: SELECT count(*) FROM customers WHERE phone = ?
        DB -->> Repo: 0 (No duplicate)
        Repo -->> Svc: false
    end

    Svc ->> Svc: create Customer & Address entities
    Svc ->> Repo: saveCustomerWithAddress(customer, address)
    Repo ->> DB: INSERT INTO customers (...); INSERT INTO addresses (...)
    DB -->> Repo: Success (customer_id = 101)
    Repo -->> Svc: CustomerRecord
    Svc -->> Ctrl: RegistrationResult(SUCCESS, customer_id)
    Ctrl -->> View: HTTP 201 Created / Redirect to Profile
    View -->> Customer: Display registration success & address card
```

### Day 1: Project Inception, Environment Setup & Shared Data Contracts
* **Goal**: Establish the engineering repository and freeze shared architectural contracts.
* **Member 1 (Customer Lead)**: Document business validation rules for local users (Vietnamese phone regex) and tourists (passport, email, hotel room). Initialize `TASK_ASSIGNMENT.md`.
* **Member 2 (Fulfillment Lead / YOU)**: Set up the 3-layer directory structure (`presentation/`, `controllers/`, `domain/`, `data_access/`, `tests/`). Define the shared Order State Lifecycle Enum (`PLACED`, `CONFIRMED`, `PREPARING`, `READY`, `DELIVERING`, `DELIVERED`). Establish GitHub pull request templates.
* **Member 3 (Data Lead)**: Author relational DDL schema `01_init_schema.sql` and author mock seed dataset `02_seed_saigonbite_data.sql` for HCMC hub locations.

### Day 2: Requirements Analysis, Use Case Elaboration & SSDs
* **Goal**: Produce formal UML requirements specifications for target use cases.
* **Member 1 (Customer Lead)**: Author the Fully Developed Use Case Description for UC #1 (Register Customer & Manage Addresses) with pre/post-conditions and alternate flows. Draw System Sequence Diagram (SSD).
* **Member 2 (Fulfillment Lead / YOU)**: Draw UML Activity Diagram detailing the dual-path onboarding decision logic (local phone vs. tourist passport). Map candidate events for hub capacity management. Draft Customer/Order State Machine Diagrams.
* **Member 3 (Data Lead)**: Formulate the Domain Model Class Diagram (DMCD) and establish the system-wide CRUD Verification Matrix.

### Day 3: 3-Layer Architectural Design, CRC Cards & DCDs
* **Goal**: Allocate architectural responsibilities across Presentation, Controller, Domain, and Data Access layers.
* **Member 1 (Customer Lead)**: Create Figma wireframes for registration and address management forms. Create CRC cards for presentation boundary views and controllers.
* **Member 2 (Fulfillment Lead / YOU)**: Model the Design Sequence Diagram (DSD) illustrating layer interactions: View $\rightarrow$ Controller $\rightarrow$ Service $\rightarrow$ Repository $\rightarrow$ Database. Formulate validation response contracts.
* **Member 3 (Data Lead)**: Draft 3-Layer Design Class Diagram (DCD) specifying method signatures, types, and navigation visibility. Map persistent classes to relational database tables.

### Day 4: Vertical Slice Implementation & Construction
* **Goal**: Write functional, production-grade source code adhering to 3-layer separation.
* **Member 1 (Customer Lead)**: Implement Presentation UI templates for registration and address modal. Implement `CustomerController` parsing HTTP parameters and routing requests.
* **Member 2 (Fulfillment Lead / YOU)**: Implement Domain layer entities: `Customer`, `Address`, `CustomerType` enum, and `CustomerRegistrationService` validating phone formats and passport credentials.
* **Member 3 (Data Lead)**: Implement Data Access layer: `CustomerRepository` and `AddressRepository` utilizing parameterized SQL queries matching `01_init_schema.sql`.

### Day 5: Post-Condition Automated Testing & Verification
* **Goal**: Execute automated unit and integration tests derived directly from use case post-conditions.
* **Member 1 (Customer Lead)**: Formulate test specification derived from UC #1 post-conditions (successful registration, duplicate phone rejection, hotel address binding).
* **Member 2 (Fulfillment Lead / YOU)**: Implement and execute automated `pytest` test suites in `tests/test_customer_registration.py`. Record pass/fail execution results and rectify edge cases.
* **Member 3 (Data Lead)**: Execute database integrity test suite verifying foreign key constraints, cascading deletes, and transaction rollback mechanics.

### Day 6: Subsystem Integration, Sprint Review & Retrospective
* **Goal**: Merge code, demonstrate live working slice, and package Iteration 1 deliverables.
* **Member 1 (Customer Lead)**: Conduct live end-to-end customer registration and address CRUD demo. Capture stakeholder feedback in Assumption Log.
* **Member 2 (Fulfillment Lead / YOU)**: Facilitate team sprint retrospective to evaluate team velocity. Tag Git milestone commit `iteration-1-complete`.
* **Member 3 (Data Lead)**: Audit schema consistency between domain code and SQL scripts. Compile documentation package for Part 1 proposal inclusion.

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

The project risk register identifies five critical operational, technical, and process risks, evaluated by severity and paired with concrete technical mitigations:

| Risk ID | Category | Risk Description | Severity | Concrete Mitigation Strategy | Owner |
| :---: | :--- | :--- | :---: | :--- | :---: |
| **RSK-01** | **Operational Fulfillment** | **Peak-Hour Kitchen Overload & Station Bottlenecks**<br>During lunch and dinner rushes, hubs exceed their active cooking capacity, causing prolonged customer wait times and food degradation. | **HIGH** | **1. Automated Capacity Throttling**: Hub stops accepting new orders when active ticket count reaches max threshold.<br>**2. Dynamic Re-routing & Quiet-Hub Discounts**: System suggests alternative nearby hubs with excess capacity.<br>**3. Tested in Iteration 4 (UC #8)**. | **Member 2** |
| **RSK-02** | **Technical Fulfillment** | **Multi-Brand Synchronization Delays within Single Hub**<br>Orders containing dishes from different virtual brands finish at different times, causing food to go cold at the packing station. | **HIGH** | **1. Synchronized Station Sub-Ticketing**: Kitchen Display System prompts staggered start times based on preparation duration.<br>**2. Unified Packing Validation**: Order status transitions to `READY` only when all sub-tickets are scanned into the master bag in UC #8. | **Member 2** |
| **RSK-03** | **Fulfillment / Financial** | **Shipper Exceptions & COD Cash Reconciliation Discrepancies**<br>Shippers encounter unreachable customers, wrong hotel addresses, or experience cash discrepancies during end-of-shift COD handover. | **HIGH** | **1. Enforced `FAILED_DELIVERY` Protocol**: Strict 3-call rule and 10-minute timeout before order transitions to failed delivery.<br>**2. Digital COD Shift Ledger**: System maintains running cash totals collected by shipper, requiring hub manager sign-off prior to shift close (UC #10). | **Member 2** |
| **RSK-04** | **Functional / UX** | **Foreign Tourist Onboarding & Payment Decline**<br>Tourists lack Vietnamese phone numbers (+84), cannot read Vietnamese menus, and experience international card gateway declines. | **MEDIUM** | **1. Dual Registration Schema**: Dedicated passport & email onboarding path in UC #1.<br>**2. Multi-Payment Fallbacks**: Option to pay Cash-on-Delivery (COD) in VND upon hotel arrival.<br>**3. Bilingual Menu Catalogs**: English language toggle supported in UC #14. | **Member 1** & **Member 3** |
| **RSK-05** | **Process / SDLC** | **Database Schema Drift & Integration Deadlocks**<br>Three team members developing in parallel introduce conflicting database field names, foreign keys, or order state definitions. | **HIGH** | **1. Day-1 Schema Freeze**: Relational DDL schema locked in `01_init_schema.sql` before coding begins.<br>**2. Centralized Order State Enum**: Shared lifecycle states (`PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED`).<br>**3. Decoupled Mock Seed Data**: Shared `02_seed_saigonbite_data.sql` script for independent testing. | **Member 2** & **Member 3** |
