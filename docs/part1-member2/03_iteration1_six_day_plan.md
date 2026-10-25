# Section 2.3: Day-by-Day Plan for Iteration 1 (Six-Day Textbook Approach)

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Framework: The Satzinger Chapter 1 Six-Day Sprint Model

In strict accordance with the Chapter 1 methodology of *Systems Analysis and Design in a Changing World* (Satzinger, Jackson, & Burd), **Iteration 1** is planned as an intensive, time-boxed **six-day sprint**. 

The goal of Iteration 1 is to validate the architectural foundation, stand up the shared persistent data layer, and implement a complete, testable vertical slice: **Customer Registration & Address Management (UC #1)** alongside the structural baseline for **Hub Capacity Configuration (UC #13)**.

```text
========================================================================================
DAY-BY-DAY SPRINTS (TEXTBOOK ITERATION 1)
Day 1: Project Inception, Environment Setup & Shared Data Contracts
Day 2: Requirements Analysis, Use Case Elaboration & System Sequence Modeling
Day 3: 3-Layer Architectural Design, CRC Cards & Design Class Modeling
Day 4: Vertical Slice Implementation (UI, Controllers, Domain & Data Access)
Day 5: Post-Condition Automated Test Suite Execution & Defect Resolution
Day 6: Subsystem Integration, Sprint Review, Demo & Retrospective
========================================================================================
```

---

### 2. Detailed Daily Work Breakdown Across Team Members

#### Day 1: Project Inception, Environment Setup & Shared Data Contracts
* **Objective**: Establish the unified engineering environment, initialize version control, and lock down foundational shared contracts to enable conflict-free parallel work.
* **Member 1 (Customer Experience Lead)**:
  * Extract and document detailed business rules for local customer registration (10-digit Vietnamese mobile number, OTP simulation) versus foreign tourists (passport identification, email verification, hotel address flags).
  * Initialize `TASK_ASSIGNMENT.md` and repository contribution metadata.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Configure project folder structure following strict 3-layer architecture (`presentation/`, `controllers/`, `domain/`, `data_access/`, `database/`, `docs/`, `tests/`).
  * Define and formalize the standardized Order State Lifecycle Enum across domain models:
    $$\text{PLACED} \longrightarrow \text{CONFIRMED} \longrightarrow \text{PREPARING} \longrightarrow \text{READY} \longrightarrow \text{DELIVERING} \longrightarrow \text{DELIVERED}$$
  * Formulate Git branching policy and Pull Request conventions (`.github/PULL_REQUEST_TEMPLATE.md`).
* **Member 3 (Back-Office & Data Lead)**:
  * Author the Day-1 Relational DDL script (`database/schema/01_init_schema.sql`) defining core entities: `customers`, `addresses`, `hubs`, `virtual_brands`, `menu_items`, `orders`, `order_items`, `shippers`.
  * Populate realistic Ho Chi Minh City mock seed data (`database/seeds/02_seed_saigonbite_data.sql`) including District 1, District 3, and Binh Thanh hub locations.

---

#### Day 2: Requirements Analysis, Use Case Elaboration & System Sequence Modeling
* **Objective**: Transition from case study narrative to formal UML analysis specifications for Iteration 1 target use cases.
* **Member 1 (Customer Experience Lead)**:
  * Write the Fully Developed Use Case Description for **UC #1 (Register Customer & Manage Addresses)**, documenting pre-conditions, normal flow, alternate flows (duplicate phone number, invalid passport format), and post-conditions.
  * Formulate System Sequence Diagram (SSD) for the customer onboarding dialog.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Construct Activity Diagram with decision branches illustrating the dual-path onboarding workflow (Local Resident vs. Foreign Tourist).
  * Map candidate events and boundary conditions for hub capacity initialization (UC #13).
  * Draft the preliminary State Machine Diagram for persistent Customer and Order entity lifecycles.
* **Member 3 (Back-Office & Data Lead)**:
  * Formulate Domain Model Class Diagram (DMCD) capturing initial attributes and associations between `Customer`, `Address`, `Hub`, and `Order`.
  * Establish CRUD Verification Matrix (Part 2, Section 2.3) ensuring all persistent entities have lifecycle handlers.

---

#### Day 3: 3-Layer Architectural Design, CRC Cards & Design Class Modeling
* **Objective**: Allocate responsibilities and map object interactions across Presentation, Controller, Domain, and Data Access layers.
* **Member 1 (Customer Experience Lead)**:
  * Design low-fidelity UI wireframes and Figma screen flows for Customer Registration (Mobile Phone OTP form, Tourist Passport/Hotel entry modal, and Address Book CRUD).
  * Draft Class-Responsibility-Collaboration (CRC) cards for presentation view boundaries and customer controllers.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Construct the detailed Design Sequence Diagram (DSD) showing messaging across layers:
    $$\text{RegisterView} \longrightarrow \text{CustomerController} \longrightarrow \text{CustomerService} \longrightarrow \text{CustomerRepository} \longrightarrow \text{Database}$$
  * Define error handling and validation response contracts for duplicate credentials or malformed inputs.
* **Member 3 (Back-Office & Data Lead)**:
  * Construct the 3-Layer Design Class Diagram (DCD) detailing method signatures, parameter types, visibility notations (`+`, `-`, `#`), and navigation arrows for the customer and address subsystems.
  * Formalize Object-Relational Database Mapping (ORM/Data Access Layer contract) matching SQL table definitions.

---

#### Day 4: Vertical Slice Implementation (UI, Controllers, Domain & Data Access)
* **Objective**: Write clean, production-grade source code for classes and persistence layers adhering to the 3-layer architecture.
* **Member 1 (Customer Experience Lead)**:
  * Implement Presentation UI components: Customer Registration form template and interactive Address Management modal.
  * Implement `CustomerController` orchestrating input sanitization, HTTP request parsing, and delegation to domain services.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Implement the core Domain layer: `Customer` entity, `Address` entity, `CustomerType` enum (`LOCAL`, `TOURIST`), and `CustomerRegistrationService`.
  * Enforce business validation rules: 10-digit Vietnamese phone regex `^(03|05|07|08|09)[0-9]{8}$`, passport alphanumeric rules, and address geo-coordinates.
* **Member 3 (Back-Office & Data Lead)**:
  * Implement Data Access layer: `CustomerRepository` and `AddressRepository` containing parameterized SQL queries / SQLite connectors (`create_customer`, `find_by_phone`, `find_by_email`, `add_address`, `get_addresses_by_customer_id`).
  * Verify local SQLite/MySQL persistence against `01_init_schema.sql`.

---

#### Day 5: Post-Condition Automated Test Suite Execution & Defect Resolution
* **Objective**: Execute rigorous automated unit and integration tests derived directly from use case post-conditions.
* **Member 1 (Customer Experience Lead)**:
  * Define detailed test cases mapped to UC #1 post-conditions:
    * *TC-01*: Successful registration of local customer with unique phone number;
    * *TC-02*: Rejection of duplicate mobile number;
    * *TC-03*: Successful registration of tourist with passport and hotel address;
    * *TC-04*: Address addition and default delivery address designation.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Write automated test suites in `tests/test_customer_registration.py` utilizing `pytest`.
  * Execute test suites, verify $100\%$ pass rates, capture test execution logs, and resolve edge-case validation defects.
* **Member 3 (Back-Office & Data Lead)**:
  * Author persistence integrity test suite verifying foreign key constraints between `customers` and `addresses` tables, cascading delete rules, and data rollback behavior.

---

#### Day 6: Subsystem Integration, Sprint Review, Demo & Retrospective
* **Objective**: Merge individual branches, execute end-to-end integration demo, and compile Iteration 1 project artifacts.
* **Member 1 (Customer Experience Lead)**:
  * Demonstrate live end-to-end registration and address creation in the UI environment.
  * Document user feedback and update the project Assumption Log.
* **Member 2 (Fulfillment Operations Lead / YOU)**:
  * Lead the Sprint Retrospective meeting: analyze velocity, evaluate team bottlenecks, and document Iteration 1 lessons learned.
  * Tag the Git milestone commit (`iteration-1-complete`) and verify all member commit logs.
* **Member 3 (Back-Office & Data Lead)**:
  * Verify schema consistency between code entities and SQL scripts.
  * Package the Iteration 1 documentation package into the Part 1 proposal appendix.
