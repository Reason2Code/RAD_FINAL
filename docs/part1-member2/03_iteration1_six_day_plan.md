# Section 2.3: Day-by-Day Plan for Iteration 1 (Six-Day Textbook Approach)

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Framework: The Satzinger Chapter 1 Six-Day Sprint Model

In strict accordance with the Chapter 1 methodology of *Systems Analysis and Design in a Changing World* (Satzinger, Jackson, & Burd), **Iteration 1** is planned as an intensive, time-boxed **six-day sprint**. 

The goal of Iteration 1 is to validate the architectural foundation, stand up the Customer and Address data persistence, and implement a complete, testable vertical slice: **Customer Registration & Address Management (UC #1)**.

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

---

### 2. Day-by-Day Plan Table (Workbook Layout)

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

### 3. Day 3 & Day 4 Architectural Design Model: 3-Layer Sequence Diagram

To ensure strict separation of concerns across presentation, controller, domain, and data access layers, the sequence diagram below illustrates the exact runtime messaging implemented during Iteration 1:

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
