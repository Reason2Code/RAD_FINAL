# Section 2.1: SDLC Methodology Selection and Justification

**Author**: Member 2 (Fulfillment Operations Lead / Planning & Deployment Lead)  
**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD - Sem01_2627)  
**Instructor**: Mr. Trung Pham  

---

### 1. Selected Methodology: Iterative Unified Process (Iterative UP / Agile Scrum Hybrid)

For the development and architectural realization of SaigonBite, the team adopts an **Iterative and Incremental Software Development Lifecycle (SDLC)**, structured around the **Unified Process (UP)** framework and incorporating **Agile Scrum** time-boxed sprint discipline. This model directly follows the pedagogical framework outlined in Chapter 1 of *Systems Analysis and Design in a Changing World* (Satzinger, Jackson, & Burd), specifically patterned after the 6-iteration RMO Tradeshow System case study.

Rather than executing development through a rigid, sequential Waterfall lifecycle, the SaigonBite platform is decomposed into **six disciplined iterations**. In each iteration, the cross-functional team executes a complete cycle through the core SDLC disciplines:
1. **Initial Activities & Requirements Discovery**: Elicitation of user stories, candidate use cases, and business rules from the case study narrative.
2. **Analysis Modeling**: Specification of Activity Diagrams, System Sequence Diagrams (SSDs), and State Machine Diagrams.
3. **Architectural & Detailed Design**: Formulation of 3-layer Design Class Diagrams (View $\rightarrow$ Controller $\rightarrow$ Domain/Data Access), Interaction/Sequence Diagrams, and CRC cards.
4. **Implementation & Construction**: Wireframing/Figma prototyping and physical coding of classes, persistence entities, and database tables.
5. **Verification & Testing**: Formulation and execution of automated test suites derived directly from use case post-conditions (`pytest`).
6. **Deployment & Review**: Delivery of a verified vertical increment and milestone retrospection.

```text
Iterative Lifecycle Flow per Iteration:
┌─────────────────┐     ┌────────────────┐     ┌────────────────┐
│ 1. Requirements │ ──> │ 2. Analysis &  │ ──> │ 3. 3-Layer     │
│    Discovery    │     │    Domain SSDs │     │    Design DCDs │
└─────────────────┘     └────────────────┘     └────────────────┘
                                                       │
┌─────────────────┐     ┌────────────────┐             │
│ 6. Review &     │ <── │ 5. Post-Cond.  │ <── 4. Construction │
│    Deliverable  │     │    Test Suites │        & UI Prototype│
└─────────────────┘     └────────────────┘     └────────────────┘
```

---

### 2. Justification: Why This Approach Fits SaigonBite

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

Under an iterative lifecycle, these critical-path risks are tackled early (Iterations 1 to 4). If the kitchen capacity throttling logic or order state transition mechanics fail post-condition tests, the defects are surfaced and corrected immediately, rather than discovered during final system deployment.

#### C. Preserving Independent Vertical-Slice Ownership
The course rubric enforces strict individual accountability (Individual Contribution Factor adjusted between 0.70 and 1.00) based on student-authored use cases and $>10$ meaningful GitHub commits per member. 
By employing time-boxed iterations anchored to shared Day-1 foundational contracts (the relational DDL schema and standardized Order state lifecycle), each member can independently develop and test their assigned vertical slices:
* **Member 1 (Customer Experience Lead)**: UC #1 (Customer Onboarding) & UC #3 (Place Order);
* **Member 2 (Fulfillment Operations Lead)**: UC #8 (Kitchen Order Prep) & UC #10 (Delivery Flow);
* **Member 3 (Back-Office & Data Lead)**: UC #14 (Brand/Menu Management) & UC #16 (Management Reports).

This ensures zero cross-member blocking, eliminates merge deadlocks, and guarantees transparent individual audit trails throughout the project lifecycle.
