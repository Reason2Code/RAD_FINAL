# Section 2.5: Member 2 Proposal Presentation Slide Content & Spoken Script

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Target Duration**: ~3.3 minutes (1/3 of the 10-minute team proposal video)  
**Role in Presentation**: Section 2 Presenter (Methodology, 6-Iteration Roadmap, 6-Day Plan, Risks)  

---

### Slide 1: Development Methodology — Iterative Unified Process

#### Slide Visual Content
* **Header**: Development Methodology & Approach
* **Subtitle**: Satzinger Chapter 1 Iterative Framework Adapted for Cloud Kitchens
* **Bullet Points**:
  * **Framework**: Iterative Unified Process (UP) with Agile Scrum Sprint Discipline.
  * **Pedagogical Alignment**: Modeled on the textbook's 6-iteration RMO Tradeshow System.
  * **Full SDLC Cycles in Every Iteration**:
    * Requirements Discovery $\rightarrow$ Analysis $\rightarrow$ 3-Layer Design $\rightarrow$ Construction $\rightarrow$ Post-Condition Testing $\rightarrow$ Deployment.
  * **Why It Fits SaigonBite**:
    * High operational interdependence between Customers, Cloud Kitchens, and Shippers.
    * Eliminates late-stage integration failures through early, testable vertical slices.
* **Graphic/Diagram**: Mini-flowchart showing iterative cycle (Requirements $\rightarrow$ Analysis $\rightarrow$ Design $\rightarrow$ Code $\rightarrow$ Test).

#### Spoken Script (~45 seconds)
> *"Hello Mr. Trung Pham and fellow classmates. I am [Your Full Name], Student ID [Your ID], serving as the Fulfillment Operations and Planning Lead for SaigonBite.*
> 
> *To deliver a resilient platform for our cloud-kitchen network, our team has adopted an Iterative Unified Process model, directly implementing the textbook methodology from Chapter 1 of Satzinger, Jackson, and Burd.*
> 
> *Rather than taking a risky Waterfall approach where testing happens months later, we organize SaigonBite into six disciplined iterations. In every single iteration, we take a focused use case and execute the entire SDLC cycle: discovery, UML analysis, 3-layer design, physical coding, and automated post-condition testing.*
> 
> *This iterative cadence is essential for a cloud-kitchen environment, where physical cooking capacities, multi-brand item availability, and shipper routing must be verified early and often."*

---

### Slide 2: 6-Iteration Project Roadmap (6 Selected Use Cases)

#### Slide Visual Content
* **Header**: Six-Iteration Project Roadmap
* **Subtitle**: 1-to-1 Mapping of Our Team's 6 Selected Primary Use Cases
* **Roadmap Table**:
  * **Iteration 1**: Inception, Shared DB Contracts & Customer Onboarding (**UC #1** — Member 1).
  * **Iteration 2**: Virtual Brands & Menu Catalog Management (**UC #14** — Member 3).
  * **Iteration 3**: Cart Pricing Engine, Vouchers & Order Placement (**UC #3** — Member 1).
  * **Iteration 4**: Kitchen Fulfillment, Hub Throttling & Order Prep (**UC #8** — Member 2).
  * **Iteration 5**: Shipper Dispatch, Real-Time Delivery & COD Reconciliation (**UC #10** — Member 2).
  * **Iteration 6**: Managerial Analytics, System Hardening & Release v1.0.0 (**UC #16** — Member 3).
* **Callout Box**: *"Each iteration delivers one complete vertical slice owned by an individual member, ensuring 100% accountability."*

#### Spoken Script (~55 seconds)
> *"On this slide, you see our six-iteration project roadmap. Per the course requirements for a 3-member team, we have selected exactly six primary use cases, creating a direct one-to-one mapping across our six iterations.*
> 
> *We begin in Iteration 1 with our shared database baseline and Customer Registration, owned by Member 1.*
> 
> *In Iteration 2, Member 3 delivers Brand and Menu Catalog Management. Iteration 3 covers Order Placement, Cart Pricing, and Vouchers, led by Member 1.*
> 
> *In Iterations 4 and 5, which represent my primary operational focus, we build Kitchen Order Preparation with active capacity throttling to prevent peak-hour overload, followed by the Shipper Delivery workflow and Cash-on-Delivery reconciliation.*
> 
> *Finally, Iteration 6 delivers back-office managerial reporting and system-wide integration, culminating in our tagged GitHub release v1.0.0."*

---

### Slide 3: Day-by-Day Plan for Iteration 1 (Textbook 6-Day Approach)

#### Slide Visual Content
* **Header**: Iteration 1 — Detailed Six-Day Sprint Plan
* **Subtitle**: Textbook Chapter 1 Approach: Who Does What Each Day (UC #1)
* **Timeline Grid (Days 1 to 6)**:
  * **Day 1 (Inception & Setup)**: M1 defines customer rules; M2 sets up 3-layer repo & Order Lifecycle enums; M3 authors DDL schema & HCMC seed data.
  * **Day 2 (Requirements Analysis)**: M1 writes UC #1 description & SSD; M2 draws onboarding Activity Diagram & State Machine; M3 models DMCD & CRUD matrix.
  * **Day 3 (3-Layer Design)**: M1 wireframes registration UI & CRC cards; M2 models Design Sequence Diagram (DSD); M3 drafts 3-layer DCD & DB mapping.
  * **Day 4 (Implementation)**: M1 codes UI templates & Controllers; M2 implements Domain Entities & validation services; M3 implements Data Access Repositories.
  * **Day 5 (Testing & Verification)**: M1 defines post-condition test specs; M2 writes & runs automated pytest suites; M3 verifies database relational integrity.
  * **Day 6 (Integration & Review)**: Team executes end-to-end demo, conducts sprint retrospective, and tags milestone.

#### Spoken Script (~55 seconds)
> *"Following the strict textbook Chapter 1 approach, we plan our first development sprint—Iteration 1—over a focused six-day schedule.*
> 
> *On Day 1, we establish our technical contracts: freezing our SQL DDL schema and establishing our order lifecycle state machine so all members can develop without blocking.*
> 
> *On Day 2, we elaborate requirements into UML specifications, including System Sequence Diagrams and State Machine models.*
> 
> *On Day 3, we allocate layer responsibilities using CRC cards and formulate our 3-layer Design Class Diagram across View, Controller, and Domain.*
> 
> *On Day 4, each member builds their respective layer: Member 1 on UI and Controllers, myself on Domain Entities and validation rules, and Member 3 on Data Repositories.*
> 
> *On Day 5, we execute automated pytest test suites derived directly from use case post-conditions, verifying phone regexes, passport rules, and cascading database constraints.*
> 
> *On Day 6, we integrate our vertical slice, run an end-to-end customer registration demo, and conduct our sprint retrospective."*

---

### Slide 4: Top 5 Project Risks & Mitigation Strategies

#### Slide Visual Content
* **Header**: Project Risk Management Matrix
* **Subtitle**: Top 5 Operational & Technical Risks with Concrete Mitigations
* **Risk Summary Cards**:
  1. **RSK-01 (Kitchen Overload)**: Peak lunch/dinner rush exceeds capacity $\rightarrow$ *Mitigation*: Auto-pause order intake at 20 tickets & route to quiet hubs with incentive pricing.
  2. **RSK-02 (Multi-Brand Sync)**: Items from different virtual brands ready at different times $\rightarrow$ *Mitigation*: Kitchen Display sub-tickets with staggered cooking prompts.
  3. **RSK-03 (Shipper Exceptions & COD)**: Unreachable customers or lost cash $\rightarrow$ *Mitigation*: 3-call rule with `FAILED_DELIVERY` status & digital shift reconciliation ledger.
  4. **RSK-04 (Tourist Onboarding)**: Foreign credit card decline or lack of +84 SIM $\rightarrow$ *Mitigation*: Dual onboarding schema (Passport/Email) and Cash-on-Delivery fallback.
  5. **RSK-05 (Schema Drift)**: Merge conflicts across 3 members $\rightarrow$ *Mitigation*: Frozen Day-1 SQL DDL contract and centralized domain enums.

#### Spoken Script (~45 seconds)
> *"To ensure project feasibility, we have identified our top five operational and architectural risks.*
> 
> *Our highest operational risk is peak-hour kitchen congestion. If the District 1 hub is overwhelmed, orders stall. We mitigate this through dynamic capacity throttling, pausing new orders and offering customer discounts to redirect orders to nearby hubs like District 3.*
> 
> *Similarly, to address multi-brand cooking delays, our KDS decomposes orders into synchronized station tickets so all food finishes simultaneously.*
> 
> *On the delivery side, we establish strict protocols for failed deliveries and mandatory daily COD reconciliation.*
> 
> *Finally, to prevent team merge conflicts, our Day-1 frozen database schema and centralized domain enums guarantee clean, decoupled development across all three members.*
> 
> *Now, I will pass the presentation to Member 3, who will walk through our end-to-end business process model."*
