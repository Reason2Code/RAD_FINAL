# Use Case #14: Manage Brands and Menu Items (CRUD)

**Assigned Owner**: Member 3 (Phạm Nguyễn Khánh Đăng — `524H0006`)  
**Functional Group**: (c) Office / Admin Management with full CRUD  
**Video Presentation Topic**: Chosen by Member 3 for Part 3  
**Report Sections**: Section II (2.2.5) & Section III (3.5)

---

## Required Artifact Checklist for UC #14

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [ ] `01_description.md`: Fully Developed Use Case Description (CRUD virtual brands, menu catalogs, item prices, 86-ing stockout toggle).
- [ ] `02_activity_diagram.puml` (and `.png`): Admin catalog management, ingredient stockout trigger, real-time availability updates across hubs.
- [ ] `03_ssd.puml` (and `.png`): System Sequence Diagram with parameters (e.g. `createMenuItem()`, `toggleItemAvailability()`).
- [ ] `04_state_machine.puml` (and `.png`): `MenuItemAvailabilityState` (`AVAILABLE` $\leftrightarrow$ `OUT_OF_STOCK_86ED` $\rightarrow$ `ARCHIVED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [ ] `05_design_classes.md`: Tabulation of View (`CatalogManagementView`), Controller (`MenuCatalogController`), Domain (`CatalogService`, `VirtualBrand`, `MenuItem`), Data Access (`ICatalogRepository`, `SqlCatalogRepository`).
- [ ] `06_crc_cards.md`: Class-Responsibility-Collaboration cards.
- [ ] `07_layered_dcd.puml` (and `.png`): 3-Layer Design Class Diagram.
- [ ] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram for `toggleItemAvailability()`.
- [ ] `09_final_dcd.puml` (and `.png`): Final Design Class Diagram.
