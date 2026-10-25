# Section 2.4: Top 5 Project Risks and Mitigation Strategies

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Risk Management Framework

In accordance with SDLC best practices and iterative risk-driven development (Satzinger et al.), the SaigonBite project maintains an active Risk Management Log. Because SaigonBite operates as a multi-brand cloud kitchen with concurrent physical operations (cooking across virtual brands, shipper routing, cash collection), operational and architectural risks must be identified early and addressed through concrete technical mitigations.

The matrix below evaluates the **Top 5 Project Risks** according to their **Probability (P)**, **Impact (I)** on project success, and detailed architectural/operational mitigation strategies.

---

### 2. Operational Mitigation Workflows (Mermaid Models)

#### A. Mitigation for RSK-01: Peak-Hour Kitchen Overload & Throttling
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

#### B. Mitigation for RSK-03: Shipper Delivery Exception & COD Protocol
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

---

### 3. Comprehensive Risk Evaluation Matrix

| Risk ID | Risk Category | Risk Description | Severity (P x I) | Concrete Mitigation Strategy | Assigned Owner |
| :---: | :--- | :--- | :---: | :--- | :---: |
| **RSK-01** | **Operational / Kitchen Fulfillment** | **Peak-Hour Kitchen Overload & Station Bottlenecks**<br>During lunch (11:30–13:00) and dinner (18:00–20:00) peaks, popular hubs (e.g., District 1) receive orders exceeding active capacity, causing 60+ min delays. | **HIGH**<br>*(Prob: High, Impact: High)* | **1. Active Capacity Throttling**: The system tracks active cooking tickets per hub; when a hub reaches threshold (20 tickets), it auto-pauses intake.<br>**2. Dynamic Re-routing & Incentive Pricing**: The platform detects nearby hubs with spare capacity (e.g., District 3) and offers customers a "quiet-hub discount".<br>**3. Implemented in Iteration 4 (UC #8)**. | **Member 2** (Fulfillment Lead) |
| **RSK-02** | **Technical / Architectural** | **Multi-Brand Synchronization Failures within Single Hub**<br>A customer order combining items from multiple virtual brands (e.g., *Pho Saigon* + *Banh Mi Co Ba*) requires separate stations. Fast items get cold while slow items finish cooking. | **HIGH**<br>*(Prob: Med, Impact: High)* | **1. Synchronized Station Ticketing**: The Kitchen Display System (KDS) decomposes orders into station sub-tickets with staggered cooking start prompts.<br>**2. Unified Staging Area**: The order status only transitions to `READY` when all sub-tickets are packed into the master order bag.<br>**3. Implemented in UC #8 domain design**. | **Member 2** (Fulfillment Lead) |
| **RSK-03** | **Fulfillment / Financial** | **Shipper Dispatch Exceptions & COD Discrepancies**<br>Shippers encounter unreachable customers, ambiguous hotel room addresses, or inclement weather. In cash-on-delivery (COD) orders, cash collection errors lead to accounting losses. | **HIGH**<br>*(Prob: High, Impact: Med)* | **1. Standardized `FAILED_DELIVERY` Workflow**: If customer is unreachable after 3 recorded calls and a 10-minute wait, the order transitions to `FAILED_DELIVERY` with a mandatory photo upload.<br>**2. Digital COD Shift Ledger**: Shippers must reconcile collected cash against total order values in the app before closing shift.<br>**3. Implemented in Iteration 5 (UC #10)**. | **Member 2** (Fulfillment Lead) |
| **RSK-04** | **Functional / User Experience** | **Foreign Tourist Onboarding & Payment Rejection**<br>Foreign tourists visiting Ho Chi Minh City lack Vietnamese SIM cards (+84), cannot navigate Vietnamese-only menus, and experience credit card authorization declines via local gateways. | **MEDIUM**<br>*(Prob: Med, Impact: Med)* | **1. Dual Customer Registration Schema**: Specialized onboarding path in UC #1 requiring only Passport Number, Email, and Hotel Address/Room Number.<br>**2. Multi-Payment Fallbacks**: In addition to international Visa/Mastercard processing, tourists can select Cash-on-Delivery (COD) in VND upon hotel drop-off.<br>**3. Bilingual UI Catalogs**: English language toggle for menus in UC #14. | **Member 1** (Customer Lead) & **Member 3** |
| **RSK-05** | **Engineering / SDLC Process** | **Database Schema Drift & Integration Deadlocks**<br>Three team members working in parallel on isolated vertical slices introduce conflicting database column names, foreign key definitions, or order status enums. | **HIGH**<br>*(Prob: Med, Impact: High)* | **1. Day-1 Schema Freezing**: Table schemas and foreign keys are locked in `01_init_schema.sql` before coding starts.<br>**2. Centralized Order State Enum**: Status transitions (`PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED`) are declared once in the domain model and strictly shared.<br>**3. Independent Test Mocking**: Members test controllers using isolated repository fixtures before merging. | **Member 2** (Planning Lead) & **Member 3** |

---

### 4. Monitoring and Review Cadence

Risk statuses are reviewed at the conclusion of every iteration during the team Sprint Review. Any emerging risk with an impact score exceeding acceptable thresholds triggers an architectural spike before proceeding to the subsequent iteration.
