# Section 1.3: Project Schedule & Gantt Timeline

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.3.1 Sprint 1 Project Schedule & Gantt Timeline

**Author**: Nguyễn Việt Anh (`524H0003`)

### Sprint 1 Overview
- **Sprint Duration**: November 4 – November 16, 2026 (13 days)
- **Sprint Goal**: Complete Section I (Business Requirements), Section II (System Requirements Analysis), and Section III (System Requirements Design) for all 6 use cases.
- **Hard Deadline**: Monday, November 16, 2026 at 23:59

### Gantt Chart

```mermaid
gantt
    title Sprint 1 (Part 2) - SaigonBite Platform
    dateFormat  YYYY-MM-DD
    axisFormat  %m/%d

    section Part 1 Completion
    Part 1 Proposal Submission          :done, p1, 2026-11-04, 2026-11-08
    Lecturer Feedback Received          :milestone, fb, 2026-11-08, 0d

    section Sprint 1 - Iteration 2 (Analysis)
    UC #1 & UC #14 Domain Models        :active, it2, 2026-11-09, 2026-11-12
    Global Analysis (2.1.1 - 2.1.7)     :it2g, 2026-11-09, 2026-11-12
    Section I Minimal Additions         :it2s, 2026-11-09, 2026-11-12

    section Sprint 1 - Iteration 3 (Design)
    UC #3, #8, #10, #16 Models & DSDs   :it3, 2026-11-13, 2026-11-16
    Section III Design Artifacts        :it3d, 2026-11-13, 2026-11-16
    CRUD Verification Matrix            :it3c, 2026-11-13, 2026-11-16

    section Milestones
    Part 2 Submission Deadline          :milestone, deadline, 2026-11-16, 0d
```

### Detailed Milestone Schedule

| Date | Milestone | Owner | Deliverables |
| :--- | :--- | :--- | :--- |
| **Nov 4 (Wed)** | Sprint 1 Kickoff | Member 2 (Sprint Master) | Sprint planning, task assignment, branch creation |
| **Nov 8 (Sun)** | Part 1 Submission | All Members | `TeamF8_Proposal_for_SaigonBite-1.pdf` submitted |
| **Nov 9 (Mon)** | Iteration 2 Start | All Members | Begin UC #1, #14 domain models; Global analysis |
| **Nov 12 (Thu)** | Iteration 2 Complete | All Members | Analysis artifacts for UC #1, #14; Section I additions |
| **Nov 13 (Fri)** | Iteration 3 Start | All Members | Begin UC #3, #8, #10, #16 design artifacts |
| **Nov 15 (Sun)** | Design Sprint | All Members | Complete 3-layer design, DSDs, Final DCDs |
| **Nov 16 (Mon) 23:59** | **Part 2 Hard Deadline** | All Members | Master Word Report + Excel Workbook + Git commits |

### Daily Stand-up Schedule
- **Time**: 09:00 AM daily (Nov 9 – Nov 16)
- **Duration**: 15 minutes
- **Format**: What did you complete? What will you do today? Any blockers?
- **Recorded in**: Excel Workbook → `Daily Stand-ups` sheet

### Burndown Tracking
- **Total Story Points**: 38 marks (Part 2 weight)
- **Target Velocity**: ~3 marks/day
- **Tracked in**: Excel Workbook → `Sprint Burndown` sheet
