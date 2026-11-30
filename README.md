# SaigonBite — Online Food Delivery Hub Platform (OFDH)

**Course**: Requirements Analysis and Design (RAD) — Sem01_2627  
**Instructor / Product Owner**: Mr. Trung Pham  
**Team**: Team F8 (3 Members)  
**Milestone**: Sprint 1 / Part 2 Submission (Sections I, II, III)  
**Submission Deadline**: **Monday, 16 November 2026 at 23:59**  
**Sprint Review & Demo**: **Monday, 23 November 2026 (10 minutes, all speak)**

---

## 1. Team Ownership & Responsibilities

| Student ID | Full Name | Primary Role | Global Ownership (Sec I & Sec 2.1 / 2.3) | Assigned Use Cases (Sec II & III) | Presentation Topic |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **524H0003** | **Nguyễn Việt Anh** | Customer Experience Lead | • Section I (`1.1`, `1.2`, `1.3`, `1.7`)<br>• Section `2.3.1`: Customer CRUD Verification | • **UC #1**: Register Customer & Address (CRUD)<br>• **UC #3**: Place an Order | **UC #3** |
| **524H0023** | **Huỳnh Trần Thiên Phú** | Fulfillment Operations Lead *(Sprint Master)* | • Architecture, Master Scaffolding, Swimlane (`1.5`/`1.6`), DMD (`2.1.7`)<br>• Section `2.3.2`: Kitchen & Shipper CRUD Verification | • **UC #8**: Prepare Order / KDS<br>• **UC #10**: Deliver Order / COD | **UC #10** |
| **524H0006** | **Phạm Nguyễn Khánh Đăng** | Back-Office & Data Lead | • Section 2.1 (`2.1.1` - `2.1.5`)<br>• Section `2.3.3` & `2.3.4`: Brand/Admin CRUD & Master Cross-Check | • **UC #14**: Manage Brands & Menus (CRUD)<br>• **UC #16**: Produce Management Reports | **UC #14** |

---

## 2. Quick Start: How to Commence Work

Follow these 6 steps to start working immediately in parallel without merge conflicts.

### Step 1: Branch from `develop`
Never push directly to `main` or `develop`. Create a dedicated feature branch for your student account:
```bash
git checkout develop
git pull origin develop
git checkout -b part2-<your-name>   # e.g., part2-vietanh, part2-khanhdang, part2-thienphu
```

---

### Step 2: Previewing Diagrams in VS Code
All diagrams in this repository are written in native **GitHub-flavored Mermaid** inside Markdown (`.md`) files.  
To view diagrams side-by-side while writing:
- Open any `.md` file in VS Code.
- Press **`Ctrl + Shift + V`** (Open Preview) or **`Ctrl + K, V`** (Open Preview to the Side).
- *No Java or PlantUML extensions required.*

---

### Step 3: Complete Assigned Section 1 & Section 2 Files
Inspect the assigned markdown files and replace the `<!-- [PLACEHOLDER] -->` blocks:

* **Member 1 (`524H0003`)**:
  * [01_approval_record.md](docs/section1_business_requirements/01_approval_record.md): Lecturer feedback log from Part 1.
  * [02_org_chart.md](docs/section1_business_requirements/02_org_chart.md): Team org chart & RACI matrix.
  * [03_gantt_timeline.md](docs/section1_business_requirements/03_gantt_timeline.md): Schedule & milestone timeline.
  * [05_requirements_list.md](docs/section1_business_requirements/05_requirements_list.md): 12 Functional & 4 Non-Functional Requirements.
  * [2.3_crud_verification_matrix.md](docs/section2_global_analysis/2.3_crud_verification_matrix.md) $\rightarrow$ **Section 2.3.1**: Customer Actor CRUD Verification.
* **Member 2 (`524H0023`)**:
  * [04_business_process_swimlane.md](docs/section1_business_requirements/04_business_process_swimlane.md): 5-lane master business process model.
  * [2.1.7_domain_class_model_diagram.md](docs/section2_global_analysis/2.1.7_domain_class_model_diagram.md): Conceptual domain model (DMD).
  * [2.3_crud_verification_matrix.md](docs/section2_global_analysis/2.3_crud_verification_matrix.md) $\rightarrow$ **Section 2.3.2**: Kitchen Staff & Shipper CRUD Verification.
* **Member 3 (`524H0006`)**:
  * [2.1.1_system_narrative.md](docs/section2_global_analysis/2.1.1_system_narrative.md): System narrative and operational overview.
  * [2.1.2_users_and_goals.md](docs/section2_global_analysis/2.1.2_users_and_goals.md): Users and business goals table.
  * [2.1.3_list_of_events.md](docs/section2_global_analysis/2.1.3_list_of_events.md): External, temporal, and state events table.
  * [2.1.4_list_of_actors.md](docs/section2_global_analysis/2.1.4_list_of_actors.md): Primary, secondary, and external actors catalog.
  * [2.1.5_list_of_use_cases_and_ownership.md](docs/section2_global_analysis/2.1.5_list_of_use_cases_and_ownership.md): Master use case ownership matrix.
  * [2.1.6_use_case_diagram.md](docs/section2_global_analysis/2.1.6_use_case_diagram.md): Global system use case diagram (`<<include>>`, `<<extend>>`).
  * [2.3_crud_verification_matrix.md](docs/section2_global_analysis/2.3_crud_verification_matrix.md) $\rightarrow$ **Section 2.3.3 & 2.3.4**: Brand Manager/Admin CRUD & Master System-Wide Cross-Check Matrix.

#### Summary of Section 2.3 CRUD Verification Split by Actor
| Report Subsection | Target Actor(s) | Assigned Owner | Tracked Persistent Entities |
| :--- | :--- | :---: | :--- |
| **2.3.1** | **Customer** | **Member 1** (`524H0003`) | `Customer`, `Address`, `Order`, `OrderItem`, `PaymentTransaction`, `Voucher` |
| **2.3.2** | **Kitchen Staff** & **Shipper** | **Member 2** (`524H0023`) | `PrepTicket`, `Order` (State), `MenuItem` (Stockout), `DeliveryAssignment` |
| **2.3.3** | **Brand Manager** & **Admin** | **Member 3** (`524H0006`) | `VirtualBrand`, `MenuItem` (Catalog), `Hub`, `OperationalReport` |
| **2.3.4** | **System-Wide Matrix** | **Member 3** (`524H0006`) | Consolidated cross-check of all 10 domain entities |

---

### Step 4: Author Your 2 Assigned Use Cases (9-Artifact Standard)
Navigate to your assigned directories under `use-cases/`. For **each** of your 2 use cases, create the standard 9 deliverable files:

```text
use-cases/<UC_FOLDER>/
├── 01_description.md              # Section II: Fully Developed Use Case Description
├── 02_activity_diagram.md         # Section II: Mermaid flowchart TD (swimlane / partitions)
├── 03_ssd.md                      # Section II: Mermaid sequenceDiagram (Actor <-> :System)
├── 04_state_machine.md            # Section II: Mermaid stateDiagram-v2 (Entity lifecycle)
├── 05_design_classes.md           # Section III: 3-Layer Class Catalog (View, Controller, Domain, Repo)
├── 06_crc_cards.md                # Section III: Class-Responsibility-Collaboration Cards
├── 07_layered_dcd.md              # Section III: Mermaid classDiagram (Grouped by layer package)
├── 08_design_sequence_diagram.md  # Section III: Mermaid sequenceDiagram (Multi-object message flow)
└── 09_final_dcd.md                # Section III: Mermaid classDiagram (Full attributes, methods, types)
```

Refer to the checklist inside each `use-cases/<UC_FOLDER>/README.md` for suggested method signatures, state lifecycles, and layer definitions.

---

### Step 5: Git Commit Protocol (>10 Commits Requirement)
The grading rubric strictly requires **>10 meaningful commits per student** from their own GitHub accounts.

#### Commit Format
Always tag your Student ID and use imperative present tense:
```bash
git commit -m "<UC#|Section>: <action description> (<StudentID>)"
```

#### Example Commit Series (Member 2: `524H0023`):
```bash
git commit -m "UC8: draft fully developed use case description (524H0023)"
git commit -m "UC8: add kitchen ticket split activity diagram (524H0023)"
git commit -m "UC8: specify system sequence diagram and method signatures (524H0023)"
git commit -m "UC8: model order fulfillment state machine (524H0023)"
git commit -m "UC8: define three-layer design classes and CRC cards (524H0023)"
git commit -m "UC8: add layered and final design class diagrams (524H0023)"
git commit -m "UC8: implement multi-object design sequence diagram (524H0023)"
git commit -m "UC10: draft delivery and shipper dispatch description (524H0023)"
git commit -m "UC10: add shipper QR custody and COD transit activity diagram (524H0023)"
git commit -m "UC10: add SSD, 3-layer DCD, and shift reconciliation DSD (524H0023)"
```

---

### Step 6: Review, Merge, and Final Assembly
1. **Push your branch**:
   ```bash
   git push origin part2-<your-name>
   ```
2. **Merge into `develop`**:
   Sprint Master merges feature branches into `develop` using non-fast-forward (`--no-ff`) to preserve commit history.
3. **Assemble Final Report**:
   - Copy diagrams and text from markdown files into [deliverables/TeamF8_BRS_SRS_for_SaigonBite.docx](deliverables/TeamF8_BRS_SRS_for_SaigonBite.docx).
   - Ensure the author Student ID is clearly visible under **every** section heading, table, and diagram caption.
   - Delete all blue guidance boxes from the template before exporting to PDF.
   - Update Table of Contents, verify Word heading levels, and export to PDF with active bookmarks.

---

## 3. Architecture & Grading Guardrails

> [!IMPORTANT]
> Keep these mandatory requirements in mind while drafting your artifacts:

1. **Strict Three-Layer Architecture**:
   In Section III (DCD & DSD), interactions must flow cleanly through:
   $$\text{View / Boundary} \longrightarrow \text{Controller} \longrightarrow \text{Domain Service / Entity} \longrightarrow \text{Data Access / Repository}$$
   *Direct calls from View to Domain or Repository will be penalised.*
2. **Author Identification**:
   Mr. Trung Pham requires student attribution on every page. Always place your name and Student ID at the top of your files and diagram notes.
3. **Sprint 2 Sections**:
   In the final Word document, keep Section IV (Database Design) and Section V (UI Prototype) as **blank headings with the text "Sprint 2 / Part 3"**. Do not delete them.
4. **Workbook Alignment**:
   Ensure User Story IDs (`US-09` through `US-20`) in `deliverables/TeamF8_RAD_Sem01_2627_Team_Workbook.xlsx` match the use case numbers modeled in Section II and Section III.

---

## 4. Repository File Map

```text
RAD_FINAL/
├── deliverables/                               # Hand-in Package
│   ├── TeamF8_BRS_SRS_for_SaigonBite.docx      # Master Word report draft
│   ├── TeamF8_BRS_SRS_for_SaigonBite.pdf       # Final PDF export (Due Nov 16)
│   ├── TeamF8_Presentation_for_SaigonBite.pptx # 10-minute presentation slides
│   └── TeamF8_RAD_Sem01_2627_Team_Workbook.xlsx# 19-sheet Excel workbook
│
├── docs/
│   ├── part1-proposal/                         # Baseline Part 1 Proposal PDF
│   ├── section1_business_requirements/         # Section I Docs & Diagrams
│   └── section2_global_analysis/               # Section 2.1 Global Analysis Docs & Diagrams
│
├── use-cases/                                  # Section II & III Use Cases
│   ├── UC1_RegisterCustomer/                   # Member 1 (524H0003)
│   ├── UC3_PlaceOrder/                         # Member 1 (524H0003)
│   ├── UC8_PrepareOrder_KDS/                   # Member 2 (524H0023)
│   ├── UC10_DeliverOrder_COD/                  # Member 2 (524H0023)
│   ├── UC14_ManageBrandsCatalog/               # Member 3 (524H0006)
│   └── UC16_ProduceManagementReports/          # Member 3 (524H0006)
│
├── database/                                   # Database DDL & Seeds (Sprint 2)
├── src/                                        # Implementation Code (Sprint 2)
├── tests/                                      # Test Suites (Sprint 2)
├── README.md                                   # This Developer Onboarding Guide
└── Readme.txt                                  # Official submission links
```
