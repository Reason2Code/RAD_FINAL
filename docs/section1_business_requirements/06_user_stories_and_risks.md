# Section 1.3: User Story Backlog and Risk Register

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.3.1 Prioritized User Story Backlog (US-09 to US-20)

**Author**: Nguyễn Việt Anh (`524H0003`)

The story IDs below follow the official team workbook (`Product Backlog` sheet). They are the authoritative IDs used for traceability in Sections II, III, IV and V.

| Story ID | User Story | UC | Priority | Points | Sprint | Owner (ID) | Acceptance Criteria |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **US-09** | As a local customer, I want to register and sign in using my Vietnamese mobile number so that I can order without a local SIM barrier being misapplied. | UC #1 | High | 3 | Sprint 1 | `524H0003` | Validates `+84` phone regex; rejects duplicate phones; saves geocoded coordinates. |
| **US-10** | As an international tourist, I want to register using my passport details and hotel address so that I can order during my stay. | UC #1 | High | 5 | Sprint 1 | `524H0003` | Accepts passport number and hotel address; defaults to English UI; verifies identity. |
| **US-11** | As a customer, I want to combine dishes from multiple virtual brands at the same hub so that I can check out once. | UC #3 | High | 5 | Sprint 1 | `524H0003` | Displays subtotal, distance fee (15k base + 5k/km), single-voucher deduction on food only. |
| **US-12** | As a customer, I want to choose between international/local card payment and Cash on Delivery so that I can pay conveniently. | UC #3 | High | 5 | Sprint 1 | `524H0003` | Card authorizes via gateway; COD flags cash collection; COD disabled above 500,000 VND. |
| **US-13** | As a customer, I want to combine dishes from multiple virtual brands at the same hub so that the kitchen receives station tickets. | UC #8 | High | 5 | Sprint 2 | `524H0023` | KDS displays Broth/Grill/Assembly tickets; cook timers synchronize at staging. |
| **US-14** | As hub kitchen staff, I want to mark packaged orders ready on pickup racks so that shippers can collect them. | UC #8 | High | 5 | Sprint 2 | `524H0023` | Order transitions to `READY_FOR_PICKUP`; rack code assigned; hub load throttled at 90%. |
| **US-15** | As a contract shipper, I want to receive automated dispatch jobs within my delivery radius so that pickup is fast. | UC #10 | High | 5 | Sprint 2 | `524H0023` | Proximity matching triggers dispatch; QR scan binds shipper ID and sets `IN_TRANSIT`. |
| **US-16** | As a shipper, I want to confirm successful drop-offs and record collected COD cash so that my shift balances. | UC #10 | High | 5 | Sprint 2 | `524H0023` | Drop-off logs recipient signature/photo; COD increments cash balance; failures flagged. |
| **US-17** | As a virtual brand manager, I want to create, update and manage virtual brands, menus and vouchers so that the catalog stays current. | UC #14 | High | 5 | Sprint 1 | `524H0006` | Brand/MenuItem/Voucher CRUD succeeds; base prices validated > 0. |
| **US-18** | As hub kitchen staff, I want to toggle an item to "Out of Stock" immediately so that customers see accurate availability. | UC #14 | High | 3 | Sprint 1 | `524H0006` | Toggling 86-ed updates `is_available = 0` immediately; active carts are recalculated. |
| **US-19** | As an operations manager, I want to generate daily sales and capacity utilization reports so that I can balance hubs. | UC #16 | Medium | 5 | Sprint 3 | `524H0006` | Aggregates order count, revenue and prep duration grouped by hub and time bucket. |
| **US-20** | As a finance manager, I want to audit shipper transit times and reconcile daily collected COD so that cash leaks are detected. | UC #16 | Medium | 5 | Sprint 3 | `524H0006` | Reconciles shipper cash against hub deposits; flags unresolved balances. |

## 1.3.2 Top 5 Project Risks

**Author**: Nguyễn Việt Anh (`524H0003`)

| Risk ID | Risk | Impact | Likelihood | Score | Mitigation |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **R-01** | Peak-hour hub overload causes 60-minute delays and customer churn. | High | High | 9 | 90% capacity throttle, quiet-hub rerouting with subsidized distance fee, and real-time KDS load display. |
| **R-02** | International payment failures block tourist checkout. | High | Medium | 6 | Dedicated 3D-Secure international gateway, clear decline messages, and retry from order history. |
| **R-03** | Maps API outage produces wrong distance fees or invalid addresses. | Medium | Medium | 4 | Cache last-known coordinates, flag manual review, and show estimated fee with disclosure. |
| **R-04** | COD cash leakage or shift reconciliation mismatch. | High | Medium | 6 | 500,000 VND COD cap, QR pickup custody, recipient signature/photo, and end-of-shift lockout. |
| **R-05** | Real-time stockout toggle lags behind ingredient depletion. | Medium | High | 6 | Atomic stockout update, cart recalculation on checkout, and "Out of Stock" badge instead of hiding items. |

*Source: `F8_RAD_Sem01_2627_Team_Workbook - Google Sheets.pdf` (Product Backlog, Backlog & Risks) and `TeamF8_Proposal_for_SaigonBite-1.pdf` (Section 2.4–2.5).*
