# Section 2.1: SDLC Methodology Selection and Justification

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Selected Methodology: Iterative Unified Process (Iterative UP / Agile Scrum Hybrid)

For the development and architectural realization of SaigonBite, the team adopts an **Iterative and Incremental Software Development Lifecycle (SDLC)**, structured around the **Unified Process (UP)** framework and incorporating **Agile Scrum** time-boxed sprint discipline. This model directly implements the pedagogical framework outlined in Chapter 1 of *Systems Analysis and Design in a Changing World* (Satzinger, Jackson, & Burd), specifically patterned after the 6-iteration RMO Tradeshow System case study.

Rather than executing development through a rigid, sequential Waterfall lifecycle, the SaigonBite platform is decomposed into **six disciplined iterations**. In each iteration, the cross-functional team completes a full cycle across the core SDLC disciplines:

```mermaid
flowchart TD
    classDef step fill:#1e293b,stroke:#3b82f6,stroke-width:2px,color:#f8fafc;
    classDef test fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#f8fafc;
    classDef review fill:#78350f,stroke:#f59e0b,stroke-width:2px,color:#f8fafc;

    A["1. Requirements Discovery<br>(User Stories & Client Q&A)"]:::step --> B["2. Analysis Modeling<br>(Activity Diagrams & SSDs)"]:::step
    B --> C["3. 3-Layer Design<br>(DCDs, CRC Cards & DSDs)"]:::step
    C --> D["4. Construction & UI<br>(Figma, Controllers & Domain)"]:::step
    D --> E["5. Verification & Testing<br>(Pytest Post-Condition Suites)"]:::test
    E --> F["6. Working Increment Review<br>(Demo, Retrospective & Release)"]:::review
    F -.->|"Feedback Loop to Next Iteration"| A
```

---

### 2. Methodological Comparison: Iterative UP vs. Sequential Waterfall

The table and visual model below contrast why a linear Waterfall model introduces catastrophic integration risks for SaigonBite, whereas an Iterative model guarantees early risk mitigation:

```mermaid
flowchart TB
    subgraph WF ["WATERFALL MODEL: High Risk, Late Integration"]
        direction LR
        W1["All Requirements<br>(Month 1)"] --> W2["All Architecture<br>(Month 2)"]
        W2 --> W3["All Coding<br>(Month 3)"]
        W3 --> W4["Late Testing & Integration<br>(Month 4 — Crisis Zone)"]
        classDef wfStyle fill:#450a0a,stroke:#ef4444,stroke-width:2px,color:#fef2f2;
        class W1,W2,W3,W4 wfStyle;
    end

    subgraph IT ["ITERATIVE UP: Low Risk, Continuous Verification"]
        direction TB
        subgraph Sprints ["6 Parallel / Incremental Sprints"]
            direction LR
            I1["It. 1: Customer (UC 1)"] --> I2["It. 2: Catalog (UC 14)"]
            I2 --> I3["It. 3: Ordering (UC 3)"]
            I3 --> I4["It. 4: Kitchen (UC 8)"]
            I4 --> I5["It. 5: Shipper (UC 10)"]
            I5 --> I6["It. 6: Reports (UC 16)"]
        end
        classDef itStyle fill:#064e3b,stroke:#10b981,stroke-width:2px,color:#f0fdf4;
        class I1,I2,I3,I4,I5,I6 itStyle;
    end
```

---

### 3. Justification: Why This Approach Fits SaigonBite

The operational dynamics of a multi-brand cloud kitchen in Ho Chi Minh City impose specific real-world complexities that render linear development models ineffective:

#### A. High Operational Volatility and Physical Interdependence
SaigonBite's core value proposition relies on synchronizing three distinct, physically separated actor groups:
* **Customers** placing multi-brand orders (local citizens via phone OTP, tourists via passport/hotel registration);
* **Kitchen Staff** inside high-density cloud kitchen hubs cooking concurrently for multiple virtual brands under strict throughput limits;
* **Shippers** navigating Ho Chi Minh City traffic, managing cash-on-delivery (COD) reconciliation, and handling failed delivery exceptions.

An iterative approach allows the team to model, construct, and validate the customer-facing ordering slice (UC #3) in early iterations, then immediately interface it with kitchen fulfillment queue mechanics (UC #8) and shipper dispatch (UC #10) in subsequent iterations without architectural refactoring.

#### B. Early Architectural Risk Mitigation (The "Fail Early" Principle)
The SaigonBite business model carries significant technical risks:
* Cloud kitchen capacity exhaustion during lunch/dinner peak hours;
* In-flight item unavailability (stockouts occurring between cart addition and cooking);
* Multi-brand order aggregation within a single kitchen hub;
* Cash-on-delivery reconciliation discrepancies at the end of shifts.

Under an iterative lifecycle, these critical-path risks are tackled early (Iterations 1 to 5). If the kitchen capacity throttling logic or order state transition mechanics fail post-condition tests, the defects are surfaced and corrected immediately, rather than discovered during final system deployment.

#### C. Preserving Independent Vertical-Slice Ownership
The course rubric enforces strict individual accountability (Individual Contribution Factor adjusted between 0.70 and 1.00) based on student-authored use cases and $>10$ meaningful GitHub commits per member. 

By employing time-boxed iterations anchored to shared Day-1 foundational contracts (the relational DDL schema and standardized Order state lifecycle), each member independently develops and tests their assigned vertical slices:
* **Member 1 (Customer Experience Lead)**: UC #1 (Customer Onboarding) & UC #3 (Place Order);
* **Member 2 (Fulfillment Operations Lead / YOU)**: UC #8 (Kitchen Order Prep) & UC #10 (Delivery Flow);
* **Member 3 (Back-Office & Data Lead)**: UC #14 (Brand/Menu Management) & UC #16 (Management Reports).

This ensures zero cross-member blocking, eliminates merge deadlocks, and guarantees transparent individual audit trails throughout the project lifecycle.
