# Section 2.2: Six-Iteration Project Roadmap

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Roadmap Architecture Overview: 6 Iterations for 6 Selected Use Cases

Per the course requirements and team workbook specification (*"Each student selects exactly 2 main use cases: a team of 3 has 6"*), our team of 3 has selected a cohesive portfolio of **exactly 6 primary use cases**. 

Following the pedagogical structure of Chapter 1 of *Systems Analysis and Design in a Changing World* (Satzinger et al.), the project is organized into **six incremental iterations**. This establishes an exact **1-to-1 relationship** where each iteration delivers one complete, fully verified use case vertical slice across the SDLC (Requirements $\rightarrow$ Analysis $\rightarrow$ Design $\rightarrow$ Implementation $\rightarrow$ Post-Condition Testing):

```mermaid
flowchart TD
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#ffffff;

    subgraph Pipeline ["Sequential 6-Iteration Delivery Pipeline"]
        direction TB

        IT1["Iteration 1: Customer Onboarding (UC #1)<br>• Lead: Member 1<br>• Local Phone OTP & Tourist Passport Registration<br>• Customer & Address DB Tables & Post-Condition Tests"]:::m1
        
        IT2["Iteration 2: Catalog & Menus (UC #14)<br>• Lead: Member 3<br>• Virtual Brand & Menu Catalog CRUD<br>• Menu Tables, Real-Time Stockout Toggles & Tests"]:::m3

        IT3["Iteration 3: Ordering & Pricing (UC #3)<br>• Lead: Member 1<br>• Multi-Brand Cart Calculation & Delivery Tier Fee<br>• Voucher Deduction Engine, Order Tables & State (PLACED)"]:::m1

        IT4["Iteration 4: Kitchen Fulfillment (UC #8)<br>• Lead: Member 2 (YOU)<br>• Active Capacity Throttling & Priority KDS Display<br>• Multi-Station Sync & Status Transition (READY)"]:::m2

        IT5["Iteration 5: Shipper Dispatch (UC #10)<br>• Lead: Member 2 (YOU)<br>• Shipper Pickup, GPS Dispatch & Transit Navigation<br>• Cash-on-Delivery (COD) Reconciliation & FAILED_DELIVERY"]:::m2

        IT6["Iteration 6: Analytics & Hardening (UC #16)<br>• Lead: Member 3<br>• Managerial Reports (Sales, Hub Capacity & Shipper Times)<br>• Cross-Subsystem Integration & GitHub Release v1.0.0"]:::m3
    end

    IT1 -->|"Customer Profile & Address"| IT3
    IT2 -->|"Active Menus & Dishes"| IT3
    IT3 -->|"Order Placed (PLACED)"| IT4
    IT4 -->|"Order Ready (READY)"| IT5
    IT5 -->|"Delivery Completion Logs"| IT6
```

---

### 2. Six-Iteration Roadmap Matrix (Workbook Layout)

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

### 3. Traceability to Individual Contribution and Evaluation

```mermaid
flowchart LR
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:2px,color:#ffffff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:2px,color:#ffffff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:2px,color:#ffffff;

    subgraph Track1 ["Member 1: Customer Experience Track"]
        M1_UC1["UC #1: Customer Onboarding (It. 1)"]:::m1
        M1_UC3["UC #3: Place Order (It. 3 — Presentation Topic)"]:::m1
    end

    subgraph Track2 ["Member 2: Fulfillment Operations Track (YOU)"]
        M2_UC8["UC #8: Kitchen Prep & Throttling (It. 4)"]:::m2
        M2_UC10["UC #10: Delivery Flow (It. 5 — Presentation Topic)"]:::m2
    end

    subgraph Track3 ["Member 3: Back-Office & Data Track"]
        M3_UC14["UC #14: Brand & Menu Catalog (It. 2 — Presentation Topic)"]:::m3
        M3_UC16["UC #16: Management Reports (It. 6)"]:::m3
    end
```

This 1-to-1 structure ensures that every iteration is directly backed by an individual student's dedicated vertical slice, satisfying the course's strict individual authorship audit and protecting each member's 1.00 Contribution Factor.
