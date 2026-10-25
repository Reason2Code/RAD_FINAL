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
flowchart TD
    classDef dayBox fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#ffffff;
    classDef converge fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#ffffff;

    D1["Day 1: Inception & Environment<br>• M1: Local/Tourist Validation Rules<br>• M2: 3-Layer Structure & Order State Enum<br>• M3: Customer/Address DB Schema & Mock Seeds"]:::dayBox --> D2["Day 2: Requirements Analysis<br>• M1: Fully Developed UC #1 & SSD<br>• M2: Dual-Path Onboarding Activity Diagram<br>• M3: Domain Model Class Diagram & CRUD Matrix"]:::dayBox

    D2 --> D3["Day 3: 3-Layer Architectural Design<br>• M1: Figma Wireframes & CRC Cards<br>• M2: Design Sequence Diagram (DSD)<br>• M3: 3-Layer Design Class Diagram (DCD)"]:::dayBox

    D3 --> D4["Day 4: Vertical Slice Implementation<br>• M1: Presentation UI Templates & Controller<br>• M2: Domain Entities & Validation Services<br>• M3: Parameterized Repositories & SQL Tables"]:::dayBox

    D4 --> D5["Day 5: Verification & Automated Testing<br>• M1: Post-Condition Test Specification<br>• M2: Automated Pytest Suites (test_customer)<br>• M3: Database Relational Integrity Tests"]:::dayBox

    D5 --> D6["Day 6: Subsystem Integration & Review<br>• M1: Live Customer Registration Demo<br>• M2: Sprint Retrospective & Git Tagging<br>• M3: Final Schema Audit & Proposal Appendix"]:::converge
```

---

### 2. Day-by-Day Plan Table (Workbook Layout)

*(Directly aligned with [`RAD_Sem01_2627_Team_Workbook_Template.xlsx`](file:///d:/COLLEGE/PTYC/final/assigment_sources/RAD_Sem01_2627_Team_Workbook_Template.xlsx), sheet: `Iteration Plan`)*

| Day | Task | Who (student IDs) | Output | Date | Done? | Notes | Lecturer comment |
| :---: | :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Day 1** | Inception, environment setup, and baseline customer/address domain rules | M1, M2 [Your ID], M3 | 3-Layer directory structure, Customer & Address database schema tables, order state enums, initial mock seeds | Day 1 | Yes | Baseline established for parallel unblocked work | |
| **Day 2** | Requirements analysis, use case elaboration, and SSD modeling for UC #1 | M1, M2 [Your ID], M3 | Fully developed UC #1 description, onboarding Activity Diagram, System Sequence Diagram (SSD) | Day 2 | Yes | Dual-path onboarding (Local Phone vs. Tourist Passport) | |
| **Day 3** | 3-Layer architectural design, CRC cards, and interaction modeling | M1, M2 [Your ID], M3 | Figma wireframes, CRC cards, Design Sequence Diagram (DSD), 3-Layer Design Class Diagram (DCD) | Day 3 | Yes | Clean separation across View, Controller, Domain & Repositories | |
| **Day 4** | Vertical slice implementation across 3 layers | M1, M2 [Your ID], M3 | Registration UI templates, CustomerController, Customer & Address domain entities, CustomerRepository & tables | Day 4 | Yes | Clean source code adhering to 3-layer architecture | |
| **Day 5** | Verification & automated post-condition testing | M1, M2 [Your ID], M3 | Automated `pytest` suites (`test_customer.py`), database relational integrity tests, test execution logs | Day 5 | Yes | 100% test pass rate on post-conditions | |
| **Day 6** | Subsystem integration, working slice demo, and sprint retrospective | M1, M2 [Your ID], M3 | Live registration demo, sprint review log, tagged Git milestone commit, Iteration 1 packaging | Day 6 | Yes | Retrospective completed; ready for Iteration 2 | |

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
