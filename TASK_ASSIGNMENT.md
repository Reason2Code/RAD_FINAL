# Project Work-Share and Task Assignment

**Project**: SaigonBite — Online Food Delivery Hub Platform (OFDH)  
**Course**: Requirements Analysis and Design (RAD) — Sem01_2627  
**Team Size**: 3 Members  
**Workload Distribution**: Equal split (~33.3% per member)

---

## 1. Use Case Allocation Matrix

| Member | Role | Assigned Main Use Cases | Scope & Description | Presentation UC (Part 3) |
| :--- | :--- | :--- | :--- | :---: |
| **Member 1** | Customer Experience Lead | • **UC #1**: Register customer & manage addresses (CRUD)<br>• **UC #3**: Place an order | Customer onboarding (local phone & tourist passport), delivery address management, cart pricing, voucher deduction, payment selection. | **UC #3** |
| **Member 2** | Fulfillment Operations Lead | • **UC #8**: Prepare an order and mark it ready<br>• **UC #10**: Deliver an order | Order preparation lifecycle in kitchen hubs, capacity limits, shipper assignment, delivery execution, and cash collection / failed delivery status handling. | **UC #10** |
| **Member 3** | Back-Office & Data Lead | • **UC #14**: Manage brands and menu items (CRUD)<br>• **UC #16**: Produce management reports | Admin management of virtual brands, menu catalogs, item availability, and managerial reporting (sales revenue, hub capacity utilization, delivery performance). | **UC #14** |

---

## 2. Phase-by-Phase Task Breakdown

### Part 1: Project Proposal (Weight: 20%)

* **Shared Deliverables**:
  - `TeamXX_Proposal_for_SaigonBite.pdf`
  - Proposal presentation slide deck (`.pptx`)
  - Team proposal presentation video (`.mp4`, <10 minutes, all members presenting)

| Member | Area of Responsibility | Specific Deliverables |
| :--- | :--- | :--- |
| **Member 1** | Scope, Vision & Actors | • Title page, member roles, and contact details.<br>• System Vision Document (Problem statement, core capabilities, expected business benefits).<br>• Initial Stakeholders, Actors, and Use Case Ownership Table.<br>• Initial Assumption Log entries and Client Q&A questions.<br>• Present Section 1 in proposal video (~3.3 mins). |
| **Member 2** | SDLC Roadmap & Planning | • SDLC Methodology selection and justification (Iterative / Agile Scrum).<br>• 6-Iteration Project Roadmap with goals, user stories/use cases, and deliverables.<br>• Day-by-Day schedule for Iteration 1 (6-day textbook approach).<br>• Top 5 Project Risks and mitigation strategies.<br>• Present Section 2 in proposal video (~3.3 mins) and handle video export. |
| **Member 3** | Business Process & Packaging | • High-level SaigonBite End-to-End Business Process Diagram.<br>• Slide deck creation, visual alignment, and layout formatting.<br>• PDF proposal compilation and document structuring.<br>• Present Section 3 in proposal video (~3.3 mins). |

---

### Part 2: Project Deliverables Report (BRS & SRS) (Weight: 50%)

* **Shared Deliverable**: `TeamXX_BRS_SRS_for_SaigonBite.pdf` (following `RAD_Sem01_2627_Report_Template.docx` with intact navigation headings).

#### A. Team-Level Sections

| Section | Content | Responsible Member |
| :--- | :--- | :---: |
| **Front Matter & Conclusions** | Executive Summary, Conclusions, Limitations, and Recommendations | **Member 1** |
| **Section 1.1** | System Vision and Approval Record (lecturer feedback adjustments) | **Member 1** |
| **Section 1.2 & 1.3** | Organization / Stakeholder Chart, Gantt Chart, Iteration Plan, Prioritized Backlog, Risk List | **Member 2** |
| **Section 1.4 & 1.7** | Business Narrative, Assumption Log, Functional & Non-Functional Requirements List (with IDs) | **Member 1** |
| **Section 1.5 & 1.6** | Business Process Narrative, Activity Diagram with Swimlanes | **Member 3** |
| **Section 2.1 (A)** | System Narrative, Users and Goals, Actors List, Use Case Diagram | **Member 1** |
| **Section 2.1 (B) & 2.3** | Events Table, Domain Model Class Diagram, System-Wide CRUD Verification | **Member 3** |
| **Section 4.1 & 4.3** | Package Diagram, Subsystem Design, Code Integration, Tagged GitHub Release | **Member 2** |
| **Section 3 & 4.2** | Final Design Class Diagram, Persistent Class-to-Table DB Mapping, SQL Scripts (DDL/DML) | **Member 3** |
| **Section 5.1 – 5.3** | Test Plan Overview, System Deployment Plan, Demo Environment Setup Instructions | **Member 2** |

#### B. Individual Vertical Slices (Each Member Completes for Their 2 Use Cases)

Each member produces full lifecycle artifacts for their assigned use cases, labeled with their Student ID:

1. **System Requirements Analysis (Section II)**:
   - Fully Developed Use Case Descriptions (Pre-conditions, Post-conditions, Normal and Alternative flows).
   - Activity Diagram (UML specification).
   - System Sequence Diagram (SSD).
   - State Machine Diagram (minimum 1 per member).
2. **System Requirements Design (Section III)**:
   - 3-Layer Design Class Diagram (View, Controller, Domain/Data Access).
   - CRC Cards or Communication Diagram.
   - Design Sequence Diagrams showing object interactions.
3. **System Requirements Implementation (Section IV)**:
   - Database Sequence Diagrams (interactions with persistence layer).
   - UI Design (wireframes, mockups, interactive Figma prototype link).
   - Working source code for classes and methods corresponding to the use case.
4. **System Testing (Section V)**:
   - Detailed test cases directly derived from use case post-conditions.
   - Test execution results with pass/fail evidence.

---

### Part 3: Video Presentation & Defense (Weight: 30%)

* **Deliverables**:
  - `TeamXX_Presentation_for_SaigonBite.pptx`
  - `TeamXX_Project_for_SaigonBite.mp4` (maximum 15 minutes total; ~5 minutes per member)
  - `TeamXX_Presentation_Transcript.txt` / `.pdf`

#### A. Individual Presentation Requirements (5 minutes per student)

Each member presents three models for their selected primary use case:
1. **Analysis Model**: Activity diagram, SSD, pre/post-conditions linked to the state machine, and domain model mapping.
2. **Design Model**: 3-layer design class diagram, CRC / communication diagram, and detailed sequence diagram.
3. **Programming Model & UI**:
   - UI design flow (SSD mapped to UI wireframes/Figma prototype).
   - Source code implementation and database integration demonstration.
   - Post-condition test case execution with actual results.

#### B. Presentation Coordination Tasks

| Task | Responsible Member |
| :--- | :---: |
| Master PowerPoint deck template, branding, and slide consistency | **Member 1** |
| Video assembly, audio balancing, timing control (<=15 mins), and `Readme.txt` generation | **Member 2** |
| Video transcript compilation, Word navigation check, Contribution Statement, and Gen AI Usage Log | **Member 3** |

---

## 3. Submission Standards & File Checklist

* `TeamXX_Proposal_for_SaigonBite.pdf` (Part 1 proposal report)
* `TeamXX_BRS_SRS_for_SaigonBite.pdf` (Part 2 full report with active bookmarks)
* `TeamXX_Presentation_for_SaigonBite.pptx` (Part 3 slide deck)
* `TeamXX_Project_for_SaigonBite.mp4` (Part 3 video file)
* `TeamXX_Workbook.xlsx` (Completed team workbook with logs and check sheets)
* `TeamXX_MarkingSheet.xlsx` (Self-assessment score sheet)
* `Readme.txt` (Contains tagged GitHub release link, Figma prototype link, and video link)
