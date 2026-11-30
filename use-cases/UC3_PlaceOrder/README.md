# Use Case #3: Place an Order (Pricing, Vouchers, Payment)

**Assigned Owner**: Member 1 (Nguyễn Việt Anh — `524H0003`)
**Functional Group**: (a) Customer Ordering Flow
**Video Presentation Topic**: Chosen by Member 1 for Part 3
**Report Sections**: Section II (2.2.2) & Section III (3.2)

---

## Required Artifact Checklist for UC #3

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [x] `01_description.md`: Fully Developed Use Case Description (Multi-brand cart, voucher validation, payment selection).
- [x] `02_activity_diagram.puml` (and `.png`): Cart building, distance fee calculation (15k base + 5k/km), hub capacity check ($<90\%$).
- [x] `03_ssd.puml` (and `.png`): System Sequence Diagram with parameters (e.g. `submitOrder(cartItems, voucherCode, paymentMethod)`).
- [x] `04_state_machine.puml` (and `.png`): `OrderPlacementLifecycle` (`BUILDING_CART` $\rightarrow$ `PRICED` $\rightarrow$ `AWAITING_PAYMENT` $\rightarrow$ `PLACED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [x] `05_design_classes.md`: Tabulation of View, Controller, Domain, and Data Access classes.
- [x] `06_crc_cards.md`: Class-Responsibility-Collaboration cards.
- [x] `07_layered_dcd.puml` (and `.png`): Layered class diagram (`CustomerOrderView`, `OrderPlacementController`, `PricingEngine`, `IOrderRepository`). **Delivered via `layered_dcd/` folder (5 diagrams: i_domain, ii_controller, iii_ui, iv_data_access, v_all_layers).**
- [x] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram showing View $\rightarrow$ Controller $\rightarrow$ PricingService $\rightarrow$ Order $\rightarrow$ Repo $\rightarrow$ DB.
- [x] `09_final_dcd.puml` (and `.png`): Final design class diagram.
