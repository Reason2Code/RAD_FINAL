# Use Case #1: Register Customer & Manage Addresses (CRUD)

**Assigned Owner**: Member 1 (Nguyễn Việt Anh — `524H0003`)
**Functional Group**: (c) Office / Admin Management with full CRUD
**Report Sections**: Section II (2.2.1) & Section III (3.1)

---

## Required Artifact Checklist for UC #1

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [x] `01_description.md`: Fully Developed Use Case Description (Pre/Post conditions, Flow of Activities, Exceptions).
- [x] `02_activity_diagram.puml` (and `.png`): Registration flow for Local (+84 phone OTP) and Tourist (Passport/Email).
- [x] `03_ssd.puml` (and `.png`): System Sequence Diagram with typed parameters (e.g. `registerLocalCustomer(phone, otp)`).
- [x] `04_state_machine.puml` (and `.png`): `CustomerAccountState` (`PENDING_OTP` $\rightarrow$ `ACTIVE` $\rightarrow$ `SUSPENDED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [x] `05_design_classes.md`: Tabulation of View, Controller, Domain, and Data Access classes.
- [x] `06_crc_cards.md`: Class-Responsibility-Collaboration cards.
- [x] `07_layered_dcd.puml` (and `.png`): Layered class diagram (`CustomerRegistrationView`, `CustomerController`, `Customer`, `ICustomerRepository`). **Delivered via `layered_dcd/` folder (5 diagrams: i_domain, ii_controller, iii_ui, iv_data_access, v_all_layers).**
- [x] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram showing View $\rightarrow$ Controller $\rightarrow$ Service $\rightarrow$ Repo $\rightarrow$ DB.
- [x] `09_final_dcd.puml` (and `.png`): Final design class diagram with visibilities (`+`, `-`, `#`), methods, and associations.
