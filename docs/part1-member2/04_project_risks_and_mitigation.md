# Section 2.4: Top Project Risks and Mitigation Strategies

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Risk Management Framework

In accordance with SDLC best practices and iterative risk-driven development (Satzinger et al.), the SaigonBite project maintains an active Risk Management Log. Because SaigonBite operates as a multi-brand cloud kitchen with concurrent physical operations (cooking across virtual brands, shipper routing, cash collection, tourist onboarding, and external payment/map integrations), operational and architectural risks must be identified early and addressed through concrete technical mitigations.

The risk matrix below maps directly to the official **Team Workbook** (`Backlog & Risks` sheet, Rows 28–34), incorporating the **System Vision** operational challenges and **System Actors** requirements.

---

### 2. Operational Mitigation Workflows (Mermaid Models)

#### A. Mitigation for R-01: Peak-Hour Kitchen Overload & Dynamic Throttling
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

#### B. Mitigation for R-03: Shipper Delivery Exception & COD Protocol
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

### 3. Risk List Table (Workbook Layout)

*(Directly aligned with [`RAD_Sem01_2627_Team_Workbook_Template.xlsx`](file:///d:/COLLEGE/PTYC/final/assigment_sources/RAD_Sem01_2627_Team_Workbook_Template.xlsx), sheet: `Backlog & Risks`, Rows 28–34)*

| ID | Risk description | Likelihood | Impact | Score | Owner (ID) | Status | Mitigation / lecturer comment |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **R-01** | **Peak-Hour Kitchen Overload & Hub Workload Imbalance**: High demand during lunch and dinner peaks exceeds kitchen cooking capacity at popular hubs (e.g., District 1) while nearby hubs sit idle, causing long wait times, cold food, and customer cancellations. | High | High | **9** | **Member 2** | Open | Active kitchen capacity throttling (auto-pause order intake at 20 active tickets) and smart dynamic re-routing algorithm with quiet-hub discount incentives (UC #8 & UC #7). |
| **R-02** | **Multi-Brand Kitchen Station Synchronization Delays**: Dishes in a single multi-brand order finish cooking at different times across virtual brand stations (e.g., Pho vs Banh Mi), leading to food quality degradation at the staging counter. | Medium | High | **6** | **Member 2** | Open | Kitchen Display System (KDS) generates synchronized station sub-tickets with staggered cooking start prompts; master order status transitions to READY only when all sub-tickets are packed (UC #8). |
| **R-03** | **Shipper Delivery Exceptions & Manual COD Reconciliation Errors**: Shippers encounter unreachable customers, wrong hotel addresses, or inclement weather, alongside cash discrepancies during manual end-of-day COD handovers. | High | Medium | **6** | **Member 2** | Open | Standardized 3-call / 10-minute timeout protocol transitioning to FAILED_DELIVERY with photo proof; digital shift ledger in shipper mobile app requiring hub manager sign-off prior to shift close (UC #10). |
| **R-04** | **In-Flight Menu Item Stockouts (Ingredient Depletion Mid-Order)**: Menu availability is not updated in real-time when kitchen ingredients run out, leading to customer orders placed for sold-out dishes and manual cancellation calls. | High | Medium | **6** | **Member 3** | Open | Kitchen staff real-time item toggle in UC #9 / UC #14 immediately disabling sold-out dishes across customer browsing (UC #2) and validating cart items before checkout (UC #3). |
| **R-05** | **Foreign Tourist Onboarding & International Card Payment Failures**: Foreign tourists lack local (+84) phone numbers, face language barriers on menus, and experience foreign card authorization declines via local payment gateways. | Medium | High | **6** | **Member 1** | Open | Dual registration schema in UC #1 supporting Passport/Email and hotel delivery, bilingual menu display (UC #14), and Cash-on-Delivery (COD) payment fallback in VND. |
| **R-06** | **External Maps API Outages & Inaccurate Distance/Fee Estimation**: Third-party Maps API latency, rate limiting, or network failure prevents accurate delivery radius validation and dynamic distance-based delivery fee pricing. | Medium | Medium | **4** | **Member 1** | Open | Cache district-to-hub distance lookup matrix in database; apply fallback fixed-tier delivery fee if external Maps API is unreachable during checkout (UC #3). |
| **R-07** | **Database Schema Drift Across Parallel Vertical Slices**: Three team members developing in parallel introduce conflicting database column names, foreign keys, or order state lifecycle definitions. | Medium | High | **6** | **Member 2** | Open | Standardized initial DDL schema baseline, centralized order state lifecycle enum (PLACED $\rightarrow$ CONFIRMED $\rightarrow$ PREPARING $\rightarrow$ READY $\rightarrow$ DELIVERING $\rightarrow$ DELIVERED), and continuous automated pytest regression suites. |

---

### 4. Monitoring and Review Cadence

Risk statuses are reviewed at the conclusion of every iteration during the team Sprint Review. Any emerging risk with an impact score exceeding acceptable thresholds triggers an architectural spike before proceeding to the subsequent iteration.
