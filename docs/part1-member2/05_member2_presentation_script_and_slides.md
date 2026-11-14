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
* **Key Points**:
  * **Framework**: Iterative Unified Process (UP) with Agile Scrum Sprint Discipline.
  * **Pedagogical Alignment**: Modeled on the textbook's 6-iteration RMO Tradeshow System.
  * **Full SDLC Cycles in Every Iteration**:
    * Requirements $\rightarrow$ Analysis $\rightarrow$ 3-Layer Design $\rightarrow$ Coding $\rightarrow$ Testing $\rightarrow$ Review.
  * **Why It Fits SaigonBite**:
    * Interdependence between Customers, Kitchen Hubs, and Shippers verified in early slices.
    * Eliminates late-stage integration failures through early, testable vertical increments.

```mermaid
flowchart TD
    classDef step fill:#1e293b,stroke:#3b82f6,stroke-width:1.5px,color:#f8fafc;
    classDef test fill:#064e3b,stroke:#10b981,stroke-width:1.5px,color:#f8fafc;
    classDef review fill:#78350f,stroke:#f59e0b,stroke-width:1.5px,color:#f8fafc;

    A["1. Requirements Discovery"]:::step --> B["2. UML Analysis Modeling"]:::step
    B --> C["3. 3-Layer Design Architecture"]:::step
    C --> D["4. Physical Implementation & UI"]:::step
    D --> E["5. Automated Pytest Verification"]:::test
    E --> F["6. Working Increment & Retrospective"]:::review
    F -.->|"Continuous Feedback Loop"| A
```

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
* **Roadmap Diagram**:

```mermaid
flowchart TD
    classDef m1 fill:#1e3a8a,stroke:#60a5fa,stroke-width:1.5px,color:#fff;
    classDef m2 fill:#064e3b,stroke:#34d399,stroke-width:1.5px,color:#fff;
    classDef m3 fill:#701a75,stroke:#f472b6,stroke-width:1.5px,color:#fff;

    IT1["<b>Iteration 1 (Lead: M1)</b><br>UC #1: Customer Onboarding"]:::m1
    --> IT2["<b>Iteration 2 (Lead: M3)</b><br>UC #14: Catalog & Menus"]:::m3
    --> IT3["<b>Iteration 3 (Lead: M1)</b><br>UC #3: Place Order & Cart"]:::m1
    --> IT4["<b>Iteration 4 (Lead: M2)</b><br>UC #8: Kitchen Fulfillment"]:::m2
    --> IT5["<b>Iteration 5 (Lead: M2)</b><br>UC #10: Shipper & COD"]:::m2
    --> IT6["<b>Iteration 6 (Lead: M3)</b><br>UC #16: Management Reports"]:::m3
```

* **Callout Box**: *"Each iteration delivers one complete vertical slice owned by an individual member, ensuring 100% accountability."*

#### Spoken Script (~50 seconds)
> *"On this slide, you see our six-iteration project roadmap. Strictly adhering to the course requirements for a 3-member team, we have selected exactly six primary use cases, creating a direct one-to-one mapping across our six iterations.*
> 
> *Rather than attempting to design the entire system upfront, our platform evolves incrementally. We begin in Iteration 1 with Customer Onboarding and Address Management, led by Member 1.*
> 
> *In Iteration 2, Member 3 introduces Brand and Menu Catalog Management. Iteration 3 connects them with Order Placement, Cart Pricing, and Voucher deductions, again led by Member 1.*
> 
> *In Iterations 4 and 5, which represent my primary operational focus, we build Kitchen Order Preparation with dynamic capacity throttling to prevent peak-hour overload, followed by the Shipper Delivery workflow and Cash-on-Delivery reconciliation.*
> 
> *Finally, Iteration 6 delivers back-office managerial reporting and cross-subsystem integration, culminating in our tagged GitHub release v1.0.0."*

---

### Slide 3: Day-by-Day Plan for Iteration 1 (Textbook 6-Day Approach)

#### Slide Visual Content
* **Header**: Iteration 1 — Detailed Six-Day Sprint Plan
* **Subtitle**: Textbook Chapter 1 Approach: Daily Progression for UC #1 (Customer Onboarding)
* **Daily Plan Diagram**:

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

#### Spoken Script (~50 seconds)
> *"To demonstrate our sprint discipline, we plan Iteration 1 as a focused six-day schedule patterned after Chapter 1 of the Satzinger textbook, delivering Customer Onboarding.*
> 
> *On Day 1, we conduct sprint inception: scaffolding our 3-layer architecture, defining user story backlog tasks, and establishing onboarding rules for local citizens versus tourists.*
> 
> *On Day 2, we elaborate requirements into UML models, creating a dual-path Activity Diagram and System Sequence Diagram for phone OTP and passport verification.*
> 
> *On Day 3, adhering to Satzinger's principle that database design follows requirements, we create Figma wireframes, CRC cards, and design the Customer and Address relational schema.*
> 
> *On Day 4, each member builds their assigned layer: Member 1 on View and Controller, myself on domain validation services, and Member 3 on the SQLite CustomerRepository.*
> 
> *On Day 5, we execute automated pytest suites mapped directly to use case post-conditions, verifying regex validation, duplicate phone rejections, and foreign key constraints.*
> 
> *Finally, on Day 6, we conduct an end-to-end live registration demo, complete our sprint retrospective, and tag our milestone release v0.1.0-it1 on GitHub."*

---

### Slide 4: Top 5 Project Risks (Section 4.3)

#### Slide Visual Content
* **Header**: Section 4.3: Top 5 Project Risks
* **Subtitle**: Operational & Technical Risk Assessment (from Workbook Table 4.3)
* **Risk Summary Cards**:
  1. **R-01 (Score: 9 | High × High | Owner: 524H0023 — Member 2)**  
     **Peak-Hour Kitchen Overload & Hub Imbalance**: High demand during lunch/dinner peaks exceeds cooking capacity at popular hubs (District 1) while nearby hubs sit idle, causing long wait times.
  2. **R-02 (Score: 6 | Med × High | Owner: 524H0023 — Member 2)**  
     **Multi-Brand Station Synchronization Delays**: Dishes in a single multi-brand order (e.g., Pho vs. Banh Mi) finish at different times across virtual brand stations, degrading food quality.
  3. **R-03 (Score: 6 | High × Med | Owner: 524H0023 — Member 2)**  
     **Shipper Delivery Exceptions & Manual COD Errors**: Shippers encounter unreachable customers, wrong hotel addresses, or inclement weather, alongside cash discrepancies during manual end-of-day COD handovers.
  4. **R-04 (Score: 6 | High × Med | Owner: 524H0006 — Member 3)**  
     **In-Flight Menu Item Stockouts**: Ingredients deplete mid-rush without real-time updates, leading to customer orders placed for sold-out dishes and manual cancellation calls.
  5. **R-05 (Score: 6 | Med × Med | Owner: 524H0003 — Member 1)**  
     **Foreign Tourist Onboarding & International Card Failures**: Foreign tourists lack local (+84) phone numbers, face language barriers on menus, and experience foreign card authorization declines via local payment gateways.

#### Spoken Script (~35 seconds)
> *"Finally, to anticipate operational challenges early, our team identified and scored our top five project risks, documented in Section 4.3.*
> 
> *Our highest risk, scored at 9, is peak-hour kitchen overload, where heavy demand at hubs like District 1 can create severe bottlenecks.*
> 
> *As Fulfillment Lead, I also manage Risk 2, addressing cooking delays across virtual brand stations, and Risk 3, covering shipper delivery failures and cash-on-delivery discrepancies.*
> 
> *Meanwhile, Member 3 oversees Risk 4 regarding real-time ingredient stockouts, and Member 1 monitors Risk 5 to ensure foreign tourists can onboard and pay without friction.*
> 
> *Identifying these top five risks early allows us to directly target and prioritize them across our six development iterations.*
> 
> *Now, I will pass the presentation to Member 3, who will walk through our end-to-end business process model."*
