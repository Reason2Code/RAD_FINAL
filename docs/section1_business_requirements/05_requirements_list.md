# Section 1.7: Formal Requirements List

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.7.1 Functional Requirements (FR-01 to FR-16)

**Author**: Nguyễn Việt Anh (`524H0003`)

### Subsystem: Customer Onboarding & Address Management

| ID | Requirement | Description | Priority | Source Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **FR-01** | Local Customer Registration | The system shall allow Local Customers to register an account using a valid Vietnamese mobile number, full name, password, and OTP verification. | High | UC #1 |
| **FR-02** | Tourist Customer Registration | The system shall allow Foreign Tourists to register an account using a valid email address, full name, preferred language, password, and email OTP verification without requiring a local phone number. | High | UC #1 |
| **FR-03** | Address CRUD Management | The system shall allow authenticated customers to Create, Read, Update, and Delete multiple delivery addresses tagged by location type (HOME, OFFICE, HOTEL) and designate one default address. | High | UC #1 |
| **FR-04** | Address Geolocation Validation | The system shall validate every saved delivery address via Maps API to store latitude/longitude coordinates and verify whether it falls within the 10 km service radius of at least one active SaigonBite hub. | High | UC #1, UC #3 |

### Subsystem: Customer Ordering Flow

| ID | Requirement | Description | Priority | Source Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **FR-05** | Multi-Brand Menu Browsing | The system shall allow customers to browse active hubs, virtual brands, and menu items with real-time "Available" or "Out of Stock" status badges. | High | UC #2, UC #3 |
| **FR-06** | Hub Workload Check & Rerouting | The system shall check target hub workload upon cart checkout; if the hub is BUSY, the system shall prompt rerouting to a quieter nearby hub with absorbed extra shipping fee, or require +20-minute delay confirmation for hub-exclusive brands. | High | UC #3 |
| **FR-07** | Automated Order Pricing | The system shall calculate order pricing automatically: foodSubtotal, distance-based deliveryFee, single-voucher discountAmount (applied to food subtotal only), and grandTotal. | High | UC #3 |
| **FR-08** | Single Voucher Application | The system shall allow a customer to apply at most one active, non-expired voucher per order that meets minimum spend rules. | Medium | UC #3 |
| **FR-09** | Payment Eligibility Rules | The system shall enforce payment eligibility rules: domestic gateways for Local Customers, international card gateways for Foreign Tourists, and automatic disabling of COD for HOTEL addresses or orders larger than 500,000 VND. | High | UC #3, UC #6 |
| **FR-10** | Order Persistence & Hub Workload | Upon successful checkout/payment authorization, the system shall persist the Order and OrderItem records with status PLACED and increment the assigned hub's active workload counter. | High | UC #3 |

### Subsystem: Order Tracking & Fulfillment

| ID | Requirement | Description | Priority | Source Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **FR-11** | Real-Time Order Status Tracking | The system shall allow customers to track real-time order statuses (PLACED, CONFIRMED, PREPARING, READY, DELIVERING, DELIVERED, FAILED_DELIVERY) and cancel orders only while status is PLACED. | Medium | UC #4, UC #5 |
| **FR-12** | Kitchen Staff Order Management | The system shall enable Kitchen Staff to confirm incoming orders, update preparation states, and toggle menu item availability in real time. | High | UC #7, UC #8, UC #9 |
| **FR-13** | Shipper Delivery Execution | The system shall enable Shippers to accept ready orders, confirm pickup, record delivery completion with COD cash collected, or flag FAILED_DELIVERY with failure reasons. | High | UC #10 |
| **FR-14** | Customer Complaint & Refund Processing | The system shall allow Office Staff to process customer complaints, issue full/partial refunds, and tag financial loss attribution. | Medium | UC #12 |

### Subsystem: Catalog / Reporting

| ID | Requirement | Description | Priority | Source Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **FR-15** | Admin CRUD for Hubs, Brands, Menus, Vouchers | The system shall provide IT Admins full CRUD capabilities for Hubs (including capacity limits), Virtual Brands, Menu Items, and Vouchers. | High | UC #13, UC #14, UC #15 |
| **FR-16** | Management Reporting Dashboard | The system shall generate management reports on item sales revenue, hub peak-hour workload utilization, and shipper delivery/COD reconciliation performance. | High | UC #16 |

---

## 1.7.2 Non-Functional Requirements (NFR-01 to NFR-05)

**Author**: Nguyễn Việt Anh (`524H0003`)

| ID | Category | Requirement | Measurable Metric | Verification Method |
| :--- | :--- | :--- | :--- | :--- |
| **NFR-01** | Performance | The system shall respond rapidly to order price calculation, hub capacity check, and menu availability queries even during peak lunch/dinner rushes. | < 1.5 seconds (95th percentile) for price calculation, capacity check, and menu queries under 200 concurrent orders/hub | Load test with 200 concurrent orders/hub |
| **NFR-02** | Usability | The system shall support seamless switching between Vietnamese and English for foreign tourists. | < 500 ms transition time | UI automation test |
| **NFR-03** | Security | The system shall hash customer password using Argon2, payment card details tokenized via PCI-DSS compliant gateways, and personal contact/passport data protected. | Zero plaintext passwords in DB; PCI-DSS compliance for card data | Penetration test & code review |
| **NFR-04** | Data Integrity | The system shall use atomic database transactions for inventory stockouts and hub capacity counters to prevent overselling out-of-stock dishes or exceeding hub limits. | Zero oversell incidents under concurrent load | Stress test with simulated peak load |
| **NFR-05** | Architecture | The system shall strictly follow a 3-layer object-oriented architecture (Presentation/View, Domain/Controller, Data Access/Repository). | 100% layer separation compliance; no cross-layer dependencies | Architecture review & static analysis |

---

## 1.7.3 Requirements Traceability Summary

| Requirement ID | Use Case(s) | Test Case(s) | Excel Sheet |
| :--- | :--- | :--- | :--- |
| FR-01, FR-02, FR-03, FR-04 | UC #1 | TC-01 to TC-04 | `Requirements List`, `Traceability Matrix` |
| FR-05, FR-06, FR-07, FR-08, FR-09, FR-10 | UC #3 | TC-05 to TC-12 | `Requirements List`, `Traceability Matrix` |
| FR-11 | UC #4, UC #5 | TC-13, TC-14 | `Requirements List`, `Traceability Matrix` |
| FR-12 | UC #7, UC #8, UC #9 | TC-15 to TC-17 | `Requirements List`, `Traceability Matrix` |
| FR-13 | UC #10 | TC-18, TC-19 | `Requirements List`, `Traceability Matrix` |
| FR-14 | UC #12 | TC-20 | `Requirements List`, `Traceability Matrix` |
| FR-15 | UC #13, UC #14, UC #15 | TC-21 to TC-23 | `Requirements List`, `Traceability Matrix` |
| FR-16 | UC #16 | TC-24 to TC-26 | `Requirements List`, `Traceability Matrix` |
| NFR-01 to NFR-05 | All UCs | TC-NFR-01 to TC-NFR-05 | `Requirements List`, `Test Cases` |

---

**Total**: 16 Functional Requirements (FR-01 to FR-16) + 5 Non-Functional Requirements (NFR-01 to NFR-05) = **21 Requirements**

*Source: Team Workbook "Requirements List" sheet (Pages 34-36), extracted from `F8_RAD_Sem01_2627_Team_Workbook - Google Sheets.pdf`*
