# Section 2.3: Verifying Use Cases for Actor (CRUD Verification)

This document satisfies **Section 2.3** of the Master Report (`TeamF8_BRS_SRS_for_SaigonBite.docx`) and sheet **`CRUD Check`** of the Excel Workbook (`TeamF8_RAD_Sem01_2627_Team_Workbook.xlsx`).

Per course standards (Satzinger, Ch. 3 & 4), CRUD analysis verifies that every persistent domain class is Created, Read/Reported, Updated, and Deleted (or Archived) without functional gaps. Authorship is distributed by actor ownership.

---

## 2.3.1 Verifying Use Cases for Actor: Customer
**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)  
**Scope**: Customer identity, delivery addresses, multi-brand cart, checkout, and payment.

| Data Entity / Domain Class | Create (C) | Read / Report (R) | Update (U) | Delete / Archive (D) | Verified Use Case(s) | Gap Identified? |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`Customer`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #1: Register Customer)* | None |
| **`Address`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #1: Manage Addresses)* | None |
| **`Order`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #3: Place an Order)* | None |
| **`OrderItem`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #3: Place an Order)* | None |
| **`PaymentTransaction`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #3: Checkout & Pay)* | None |
| **`Voucher`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #3: Apply Voucher)* | None |

> *Instructions for Member 1*: Fill in the brackets with `[x]` and list the specific use case IDs and operations performing each CRUD action for Customer-facing entities.

---

## 2.3.2 Verifying Use Cases for Actors: Hub Kitchen Staff & Shipper
**Assigned Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Sprint Master*)  
**Scope**: Order preparation, KDS station tickets, rack staging, proximity dispatch, transit, and COD handoff.

| Data Entity / Domain Class | Create (C) | Read / Report (R) | Update (U) | Delete / Archive (D) | Verified Use Case(s) | Gap Identified? |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`PrepTicket`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #8: Prepare Order / KDS)* | None |
| **`Order` (Fulfillment State)** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #8: Mark Ready & UC #10: Deliver)* | None |
| **`MenuItem` (Stockout Toggle)** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #8: Kitchen 86 / Stockout)* | None |
| **`DeliveryAssignment`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #10: Shipper Dispatch & COD)* | None |

> *Instructions for Member 2*: Populate CRUD verification for fulfillment entities, ensuring custody handoff and cash ledger reconciliation are accounted for.

---

## 2.3.3 Verifying Use Cases for Actors: Brand Manager & System Administrator
**Assigned Author**: Member 3 (Phạm Nguyễn Khánh Đăng — `524H0006`)  
**Scope**: Virtual brand onboarding, menu catalog management, hub operating configurations, and managerial analytics.

| Data Entity / Domain Class | Create (C) | Read / Report (R) | Update (U) | Delete / Archive (D) | Verified Use Case(s) | Gap Identified? |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **`VirtualBrand`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #14: Manage Brands)* | None |
| **`MenuItem` (Catalog)** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #14: Manage Menu Items)* | None |
| **`Hub`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #14: Configure Hub Capacity)* | None |
| **`OperationalReport`** | [ ] | [ ] | [ ] | [ ] | *(e.g. UC #16: Produce Management Reports)*| None |

> *Instructions for Member 3*: Populate CRUD verification for catalog and management reporting entities, ensuring soft-delete / archiving policies are documented.

---

## 2.3.4 Consolidated System-Wide CRUD Matrix (Cross-Check)
**Lead Coordinator**: Member 3 (`524H0006`)  
**Purpose**: Master validation ensuring every entity in the Domain Model Class Diagram (`04_domain_model_class_diagram.md`) has complete lifecycle coverage.

| Persistent Domain Entity | Primary Actor | Create Use Case | Read / Report Use Case | Update Use Case | Delete / Archive Use Case | Lifecycle Complete? |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `Customer` | Customer | UC #1 | UC #1, UC #3 | UC #1 | UC #1 (Deactivate) | Yes |
| `Address` | Customer | UC #1 | UC #1, UC #3 | UC #1 | UC #1 (Soft Delete) | Yes |
| `Order` | Customer / Staff / Shipper | UC #3 | UC #3, UC #8, UC #10, UC #16 | UC #8, UC #10 | N/A (Preserved for Audit)| Yes |
| `OrderItem` | Customer | UC #3 | UC #3, UC #8, UC #16 | UC #3 (Pre-checkout) | UC #3 (Pre-checkout) | Yes |
| `PrepTicket` | System / Staff | UC #3 (Auto) | UC #8 | UC #8 | UC #8 (Auto-archived) | Yes |
| `DeliveryAssignment` | System / Shipper | UC #8 (Auto) | UC #10 | UC #10 | N/A (Preserved in Ledger)| Yes |
| `PaymentTransaction` | Customer / Shipper | UC #3, UC #10 | UC #3, UC #10, UC #16 | UC #10 (COD Recon) | N/A (Financial Record) | Yes |
| `VirtualBrand` | Brand Manager | UC #14 | UC #3, UC #14, UC #16 | UC #14 | UC #14 (Deactivate) | Yes |
| `MenuItem` | Brand Manager / Staff | UC #14 | UC #3, UC #8, UC #14, UC #16 | UC #8, UC #14 | UC #14 (Archive) | Yes |
| `Hub` | Admin | UC #14 | UC #3, UC #8, UC #14, UC #16 | UC #14 | UC #14 (Archive) | Yes |
