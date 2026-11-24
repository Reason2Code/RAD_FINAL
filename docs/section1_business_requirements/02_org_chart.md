# Section 1.2: Project Organization Chart & RACI Matrix

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.2.1 Team F8 Organization Chart

**Author**: Nguyễn Việt Anh (`524H0003`)

```mermaid
flowchart TD
    A["Team F8 - SaigonBite Platform"]
    B["Member 1: Nguyễn Việt Anh<br/>MSSV: 524H0003<br/>Customer Experience Lead"]
    C["Member 2: Huỳnh Trần Thiên Phú<br/>MSSV: 524H0023<br/>Sprint Master & Delivery Lead"]
    D["Member 3: Phạm Nguyễn Khánh Đăng<br/>MSSV: 524H0006<br/>Backend & Integration Lead"]

    A --> B
    A --> C
    A --> D

    subgraph B1["Member 1 Responsibilities"]
        B1a["UC #1: Register Customer & Addresses"]
        B1b["UC #3: Place an Order"]
        B1c["Global Docs: Section 1.1, 1.2, 1.3, 1.7"]
        B1d["CRUD Matrix 2.3.1: Customer Actor"]
    end

    subgraph C1["Member 2 Responsibilities"]
        C1a["UC #8: Prepare Order (KDS)"]
        C1b["UC #10: Deliver Order (COD)"]
        C1c["Global Docs: Section 2.1, 2.3.2"]
        C1d["Sprint Coordination & Burndown"]
    end

    subgraph D1["Member 3 Responsibilities"]
        D1a["UC #14: Manage Brands Catalog"]
        D1b["UC #16: Produce Management Reports"]
        D1c["Global Docs: Section 2.1.7, 2.3.3"]
        D1d["Domain Model & Backend Integration"]
    end
```

### Role & Responsibility Table

| Member | Name | Student ID | Role | Primary Deliverables |
| :--- | :--- | :--- | :--- | :--- |
| Member 1 | Nguyễn Việt Anh | `524H0003` | Customer Experience Lead | UC #1, UC #3, Sections 1.1, 1.2, 1.3, 1.7, 2.3.1 |
| Member 2 | Huỳnh Trần Thiên Phú | `524H0023` | Sprint Master | UC #8, UC #10, Sections 2.1, 2.3.2, Sprint Coordination |
| Member 3 | Phạm Nguyễn Khánh Đăng | `524H0006` | Backend Lead | UC #14, UC #16, Sections 2.1.7, 2.3.3, Domain Model |

---

## 1.2.2 RACI Matrix for Sprint 1 / Part 2 Deliverables

**Author**: Nguyễn Việt Anh (`524H0003`)

| Deliverable / Activity | Member 1 (`524H0003`) | Member 2 (`524H0023`) | Member 3 (`524H0006`) |
| :--- | :---: | :---: | :---: |
| Section 1.1: System Vision & Approval Record | A | C | C |
| Section 1.2: Org Chart & RACI Matrix | R | C | C |
| Section 1.3: Gantt Timeline & Backlog | R | C | C |
| Section 1.7: Requirements List (FR/NFR) | R | C | C |
| Section 2.1.1–2.1.5: Narrative, Users, Events, Actors, UC List | C | C | R |
| Section 2.1.6: Use Case Diagram | C | C | R |
| Section 2.1.7: Domain Model Class Diagram | C | R | C |
| Section 2.3.1: CRUD Matrix (Customer) | R | C | C |
| Section 2.3.2: CRUD Matrix (Kitchen/Shipper) | C | R | C |
| Section 2.3.3 & 2.3.4: CRUD Matrix (Brand/Admin & Cross-Check) | C | C | R |
| UC #1: Register Customer (9 artifacts) | R | I | I |
| UC #3: Place an Order (9 artifacts) | R | I | I |
| UC #8: Prepare Order / KDS (9 artifacts) | I | R | I |
| UC #10: Deliver Order / COD (9 artifacts) | I | R | I |
| UC #14: Manage Brands Catalog (9 artifacts) | I | I | R |
| UC #16: Produce Management Reports (9 artifacts) | I | I | R |
| Excel Workbook Synchronization | R | R | R |
| Sprint Review Presentation | C | R | C |

**Legend**: **R** = Responsible, **A** = Accountable, **C** = Consulted, **I** = Informed
