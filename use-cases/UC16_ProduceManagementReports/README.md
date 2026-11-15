# Use Case #16: Produce Management Reports (Sales & Hub Performance)

**Assigned Owner**: Member 3 (Phạm Nguyễn Khánh Đăng — `524H0006`)  
**Functional Group**: (d) Management Reports  
**Report Sections**: Section II (2.2.6) & Section III (3.6)

---

## Required Artifact Checklist for UC #16

### Section II: Analysis Artifacts (Due: Sunday 15 Nov)
- [ ] `01_description.md`: Fully Developed Use Case Description (Manager filters by hub, brand, date range; aggregates sales, load, transit).
- [ ] `02_activity_diagram.puml` (and `.png`): Report parameter entry, SQL aggregation query execution, dashboard visualization.
- [ ] `03_ssd.puml` (and `.png`): System Sequence Diagram with parameters (e.g. `generateHubUtilizationReport(hubId, startDate, endDate)`).
- [ ] `04_state_machine.puml` (and `.png`): `ReportGenerationState` (`FILTERING` $\rightarrow$ `QUERYING_AGGREGATES` $\rightarrow$ `REPORT_RENDERED`).

### Section III: Three-Layer Design Artifacts (Due: Monday 16 Nov)
- [ ] `05_design_classes.md`: Tabulation of View (`ReportingDashboardView`), Controller (`ManagementReportController`), Domain (`ReportAnalyticsService`), Data Access (`IReportingRepository`, `SqlReportingRepository`).
- [ ] `06_crc_cards.md`: Class-Responsibility-Collaboration cards.
- [ ] `07_layered_dcd.puml` (and `.png`): 3-Layer Design Class Diagram.
- [ ] `08_design_sequence_diagram.puml` (and `.png`): Multi-object sequence diagram for `generateHubUtilizationReport()`.
- [ ] `09_final_dcd.puml` (and `.png`): Final Design Class Diagram.
