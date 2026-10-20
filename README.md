# SaigonBite — Online Food Delivery Hub Platform (OFDH)

Requirements Analysis and Design (RAD) — Sem01_2627  
Instructor: Mr. Trung Pham

---

## 1. Project Overview
SaigonBite is a multi-brand cloud kitchen platform operating in Ho Chi Minh City. This repository contains the system analysis, 3-tier architecture design, database persistence layer, prototype implementation, and automated test cases developed following the iterative SDLC methodology.

---

## 2. Team & Use Case Allocation

| Student ID | Full Name | Role | Primary Assigned Use Cases | Presentation Topic (Part 3) |
| :--- | :--- | :--- | :--- | :---: |
| `[ID 1]` | `[Student 1]` | Customer Experience Lead | **UC #1**: Register customer & manage addresses<br>**UC #3**: Place an order | **UC #3** |
| `[ID 2]` | `[Student 2]` | Fulfillment Operations Lead | **UC #8**: Prepare an order and mark it ready<br>**UC #10**: Deliver an order | **UC #10** |
| `[ID 3]` | `[Student 3]` | Back-Office & Data Lead | **UC #14**: Manage brands and menu items<br>**UC #16**: Produce management reports | **UC #14** |

---

## 3. Repository Architecture

The project follows a strict 3-Layer Design Pattern:

```text
RAD_FINAL/
├── .github/                       # Pull Request and Issue templates
├── docs/                          # Academic deliverables and reports
│   ├── part1-proposal/            # Part 1: Proposal PDF and slides
│   ├── part2-report/              # Part 2: Final BRS/SRS Report PDF & Word files
│   ├── workbooks/                 # Team Workbook & Marking Sheet (.xlsx)
│   └── modelling/                 # UML source files (.drawio, .puml)
│       ├── business-process/      # End-to-end and swimlane activity diagrams
│       ├── analysis/              # Domain models, SSDs, state machine diagrams
│       └── design/                # 3-Layer DCDs, sequence and package diagrams
├── database/                      # Persistence artifacts
│   ├── schema/                    # DDL table creation scripts
│   ├── seeds/                     # Sample initial records (Hubs, Brands, Menus)
│   └── erd/                       # Entity Relationship Diagrams
├── src/                           # System Implementation
│   ├── presentation/              # Presentation / UI layer (Templates & Static assets)
│   ├── controllers/               # Controller layer orchestrating use case events
│   ├── domain/                    # Business logic services & persistent entities
│   └── data_access/               # Data repositories and DB connectors
├── tests/                         # Post-condition derived test suites
├── TASK_ASSIGNMENT.md             # Work breakdown & responsibility matrix
├── README.md                      # Repository guide
└── Readme.txt                     # Official submission links file
```

---

## 4. Setup and Execution

### Prerequisites
- Python 3.10+ / Node.js 18+ (depending on chosen stack runtime)
- Relational Database (PostgreSQL / MySQL / SQLite)

### Database Setup
1. Execute schema initialization:
   ```bash
   # Run DDL script
   mysql -u root -p saigonbite < database/schema/01_init_schema.sql
   ```
2. Populate seed data:
   ```bash
   mysql -u root -p saigonbite < database/seeds/02_seed_saigonbite_data.sql
   ```

### Running Tests
Execute test suites derived from post-conditions:
```bash
pytest tests/
```

---

## 5. Submission Links

* **Figma UI Prototype**: `[Insert Figma URL]`
* **Tagged Release**: `https://github.com/TeamXX/saigonbite/releases/tag/v1.0.0`
* **Part 1 Proposal Video**: `[Insert Video URL]`
* **Part 3 Presentation Video**: `[Insert Video URL]`
