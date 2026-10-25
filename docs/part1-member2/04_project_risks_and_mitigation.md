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

### 2. Risk Evaluation Matrix

| Risk ID | Risk Category | Risk Description | Severity (P x I) | Concrete Mitigation Strategy | Assigned Owner |
| :---: | :--- | :--- | :---: | :--- | :---: |
| **RSK-01** | **Operational / Kitchen Fulfillment** | **Peak-Hour Kitchen Overload & Station Bottlenecks**<br>During lunch (11:30–13:00) and dinner (18:00–20:00) peaks, popular hubs (e.g., District 1) receive orders exceeding their active cooking capacity, causing 60+ minute preparation delays and food quality degradation. | **HIGH**<br>*(Prob: High, Impact: High)* | **1. Active Capacity Throttling**: The system tracks active cooking tickets per hub; when a hub reaches its threshold (e.g., 20 simultaneous tickets), it automatically pauses order intake.<br>**2. Dynamic Re-routing & Incentive Pricing**: The platform detects nearby hubs with spare capacity (e.g., District 3) and offers customers a "quiet-hub discount" or routes multi-brand items there.<br>**3. Enforced in Iteration 4 (UC #7 & UC #8)**. | **Member 2** (Fulfillment Lead) |
| **RSK-02** | **Technical / Architectural** | **Multi-Brand Synchronization Failures within Single Hub**<br>A customer order combining items from multiple virtual brands (e.g., *Pho Saigon* noodles + *Banh Mi Co Ba* sandwich) requires separate cooking stations. If one station finishes in 5 minutes while the other takes 25 minutes, food cools down or assembly delays occur. | **HIGH**<br>*(Prob: Med, Impact: High)* | **1. Synchronized Station Ticketing**: The Kitchen Display System (KDS) decomposes orders into station sub-tickets with staggered cooking start prompts (delaying fast items until slow items are nearing completion).<br>**2. Unified Staging Area**: The order status only transitions to `READY` when all sub-tickets are packed into the master order bag.<br>**3. Enforced in UC #8 domain design**. | **Member 2** (Fulfillment Lead) |
| **RSK-03** | **Fulfillment / Financial** | **Shipper Dispatch Exceptions & COD Discrepancies**<br>Shippers encounter unreachable customers, ambiguous hotel room addresses, or inclement weather (HCMC monsoon season). In cash-on-delivery (COD) orders, cash collection errors or shipper discrepancies lead to accounting losses. | **HIGH**<br>*(Prob: High, Impact: Med)* | **1. Standardized `FAILED_DELIVERY` Workflow**: If customer is unreachable after 3 recorded calls and a 10-minute wait, the order transitions to `FAILED_DELIVERY` with a mandatory photo upload.<br>**2. Digital COD Shift Ledger**: Shippers must reconcile collected cash against total order values in the app at the hub depot before closing their daily shift.<br>**3. Enforced in Iteration 5 (UC #10)**. | **Member 2** (Fulfillment Lead) |
| **RSK-04** | **Functional / User Experience** | **Foreign Tourist Onboarding & Payment Rejection**<br>Foreign tourists visiting Ho Chi Minh City lack Vietnamese SIM cards (+84), cannot navigate Vietnamese-only menus, and experience credit card authorization declines via local payment gateways. | **MEDIUM**<br>*(Prob: Med, Impact: Med)* | **1. Dual Customer Registration Schema**: Specialized onboarding path in UC #1 requiring only Passport Number, Email, and Hotel Address/Room Number.<br>**2. Multi-Payment Fallbacks**: In addition to international Visa/Mastercard processing, tourists can select Cash-on-Delivery (COD) in VND upon hotel drop-off.<br>**3. Bilingual UI Catalogs**: English language toggle for menus in UC #2/UC #14. | **Member 1** (Customer Lead) & **Member 3** |
| **RSK-05** | **Engineering / SDLC Process** | **Database Schema Drift & Integration Deadlocks**<br>Three team members working in parallel on isolated vertical slices introduce conflicting database column names, foreign key definitions, or order status enums, resulting in catastrophic merge conflicts during system integration. | **HIGH**<br>*(Prob: Med, Impact: High)* | **1. Day-1 Schema Freezing**: Table schemas and foreign keys are locked in `01_init_schema.sql` before coding starts.<br>**2. Centralized Order State Enum**: Status transitions (`PLACED` $\rightarrow$ `CONFIRMED` $\rightarrow$ `PREPARING` $\rightarrow$ `READY` $\rightarrow$ `DELIVERING` $\rightarrow$ `DELIVERED`) are declared once in the domain model and strictly shared.<br>**3. Independent Test Mocking**: Members test controllers using isolated repository fixtures before merging. | **Member 2** (Planning Lead) & **Member 3** |

---

### 3. Monitoring and Review Cadence

Risk statuses are reviewed at the conclusion of every iteration during the team Sprint Review. Any emerging risk with an impact score exceeding acceptable thresholds triggers an architectural spike before proceeding to the subsequent iteration.
