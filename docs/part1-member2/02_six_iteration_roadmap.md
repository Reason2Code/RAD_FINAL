# Section 2.2: Six-Iteration Project Roadmap

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Roadmap Architecture Overview: 6 Iterations for 6 Selected Use Cases

Per the course requirements and team workbook specification (*"Each student selects exactly 2 main use cases: a team of 3 has 6"*), our team of 3 has selected a cohesive portfolio of **exactly 6 primary use cases**. 

Following the pedagogical structure of Chapter 1 of *Systems Analysis and Design in a Changing World* (Satzinger et al.), the project is organized into **six incremental iterations**. This creates an elegant **1-to-1 mapping** where each iteration delivers one complete, fully verified use case vertical slice across the SDLC (Requirements $\rightarrow$ Analysis $\rightarrow$ Design $\rightarrow$ Implementation $\rightarrow$ Post-Condition Testing):

```text
========================================================================================
SAIGONBITE 6-ITERATION DEVELOPMENT ROADMAP (6 SELECTED USE CASES)
========================================================================================
Iteration 1: UC #1  - Customer Registration & Address Management (Member 1)
Iteration 2: UC #14 - Virtual Brand & Menu Catalog Management   (Member 3)
Iteration 3: UC #3  - Place Order, Cart Pricing & Vouchers      (Member 1)
Iteration 4: UC #8  - Kitchen Order Preparation & Hub Throttling (Member 2)
Iteration 5: UC #10 - Shipper Dispatch, Delivery Flow & COD     (Member 2)
Iteration 6: UC #16 - Managerial Analytics & Performance Reports (Member 3)
========================================================================================
```

---

### 2. Comprehensive 6-Iteration Breakdown Matrix

| Iteration | Theme & Target Use Case | User Story Mapped | Concrete Milestones & Deliverables | Lead Member |
| :---: | :--- | :--- | :--- | :---: |
| **Iteration 1**<br>*(6-Day Sprint)* | **Inception & Customer Onboarding**<br>**UC #1**: Register customer (local or tourist) and manage addresses (CRUD) | **US-01**: As a customer (local resident or foreign tourist), I want to create an account and manage delivery addresses so that I can order food quickly. | • Day-1 Relational DDL schema script (`01_init_schema.sql`).<br>• Initial HCMC mock seed data (`02_seed_saigonbite_data.sql`).<br>• Customer & Address domain entities & controllers.<br>• Automated test suite for dual registration (phone regex & passport). | **Member 1** (Lead)<br>Member 2<br>Member 3 |
| **Iteration 2** | **Catalog & Menu Management**<br>**UC #14**: Manage brands and menu items (CRUD) | **US-02**: As a hub administrator, I want to create virtual brands and maintain menu catalogs with pricing so that hubs can offer diverse cuisines online. | • Brand, Menu, and MenuItem domain entities & DCDs.<br>• Admin CRUD catalog management interface.<br>• Multi-brand menu availability data mapping.<br>• Automated test suite for menu item creation, updates, and soft deletes. | **Member 3** (Lead)<br>Member 1<br>Member 2 |
| **Iteration 3** | **Pricing Engine & Order Placement**<br>**UC #3**: Place an order (pricing, voucher deduction, payment selection) | **US-03**: As a customer, I want to build a multi-brand cart, apply a valid voucher, and view the transparent price breakdown before confirming my order. | • Cart and Pricing calculation domain services.<br>• Single-voucher deduction rule validation engine.<br>• Order placement UI with transparent price breakdown.<br>• Initial `Order` entity generation with status `PLACED`.<br>• Automated post-condition test cases for pricing arithmetic. | **Member 1** (Lead)<br>Member 3 |
| **Iteration 4** | **Kitchen Operations & Throttling**<br>**UC #8**: Prepare an order and mark it ready | **US-04**: As kitchen staff, I want to view active cooking tickets in priority order and mark them ready, while the hub automatically throttles incoming orders when capacity is full. | • Kitchen Display System (KDS) presentation view.<br>• Active order queue controller and kitchen capacity throttling guardrail.<br>• Order status transitions: `PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY`.<br>• Automated test suite verifying kitchen state transitions and capacity limits. | **Member 2** (Lead)<br>Member 1 |
| **Iteration 5** | **Shipper Dispatch & Delivery Flow**<br>**UC #10**: Deliver an order (pickup, deliver, confirm cash or report failure) | **US-05**: As a shipper, I want to pick up ready orders, navigate to the delivery address, collect cash for COD orders, or record a failed delivery reason. | • Shipper mobile UI flow (pickup, transit, cash collection, delivery).<br>• Delivery state machine transitions: `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED` / `FAILED_DELIVERY`.<br>• Cash-on-Delivery shift reconciliation service.<br>• Automated test suite for delivery completion & failure fallback. | **Member 2** (Lead)<br>Member 1<br>Member 3 |
| **Iteration 6** | **Management Reports & Deployment**<br>**UC #16**: Produce management reports (sales, hub workload, delivery performance) | **US-06**: As general manager, I want aggregated reports on sales revenue, hub capacity bottlenecks, and delivery times to optimize operations across Ho Chi Minh City. | • Managerial reporting dashboard and SQL aggregation queries.<br>• Complete system package diagram and subsystem integration.<br>• End-to-end regression test suite across all 6 use cases.<br>• Tagged GitHub release `v1.0.0` and final deployment runbook. | **Member 3** (Lead)<br>Member 2<br>Member 1 |

---

### 3. Traceability to Individual Contribution and Evaluation

* **Member 1 (Customer Experience Lead)**: Owns **UC #1** (Iteration 1) and **UC #3** (Iteration 3). Presentation topic in Part 3: **UC #3**.
* **Member 2 (Fulfillment Operations Lead / YOU)**: Owns **UC #8** (Iteration 4) and **UC #10** (Iteration 5). Presentation topic in Part 3: **UC #10**.
* **Member 3 (Back-Office & Data Lead)**: Owns **UC #14** (Iteration 2) and **UC #16** (Iteration 6). Presentation topic in Part 3: **UC #14**.

This 1-to-1 structure ensures that every iteration is directly backed by an individual student's dedicated vertical slice, satisfying the course's strict individual authorship audit and protecting each member's 1.00 Contribution Factor.
