# Section 1.1: System Vision and Approval Record

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.1.1 System Vision Summary

**Author**: Nguyễn Việt Anh (`524H0003`)

SaigonBite is a multi-brand food delivery platform that aggregates diverse virtual restaurant brands (Phở, Bánh Mì, Salads, and Western cuisine) under unified district hubs. The system enables end customers — both local residents and international tourists — to order meals through a single mobile/web application, with centralized kitchen stations preparing meals from distributed brand partners, and proximity-based shipper dispatch handling last-mile delivery.

### Platform Capabilities

- **Multi-Brand Aggregation**: Single checkout interface across multiple restaurant brands within the same district hub.
- **Dual Customer Onboarding**: Local customers authenticate via Vietnamese phone numbers (+84) with OTP verification; tourist customers register using passport numbers and hotel addresses.
- **Dynamic Pricing Engine**: Distance-based delivery fee calculation ($15{,}000$ VND base + $5{,}000$ VND per kilometer) and single-voucher deduction strictly applied to food subtotal.
- **Hub Capacity Management**: Real-time capacity threshold monitoring ($>90\%$ triggers busy redirection to prevent kitchen overload).
- **Dual-Path Payment Processing**: Domestic customers use local payment gateways with 3D-Secure; international customers use international gateway integration. Cash on Delivery (COD) is capped at $500{,}000$ VND per order.
- **Real-Time Kitchen Display System (KDS)**: Automated ticket routing to specific cooking stations (Broth, Grill, Assembly) with stockout alerts and item substitution workflows.
- **Automated Shipper Dispatch**: Proximity-based courier assignment with QR-code verification for hub pickup handoff.

### Measurable Business Benefits

| Metric | Target Value |
| :--- | :--- |
| Order throughput per hub | 200 concurrent active orders during peak hours |
| Average order calculation time | $< 1.5$ seconds |
| Multi-language interface switching | $< 500$ ms |
| Customer phone/address masking | Applied on shipper app post-delivery |

---

## 1.1.2 Approval Record Table

**Author**: Nguyễn Việt Anh (`524H0003`)

| Feedback Received on Part 1 (Lecturer Review) | What We Changed & Applied for Part 2 / Sprint 1 |
| :--- | :--- |
| Clarify financial fee absorption when rerouting orders from overloaded hubs. | Added Q1/A-01 in Section 1.4.2; SaigonBite subsidizes distance surcharges to protect customer experience during hub redirection. |
| Ensure strict three-layer architectural separation in sequence diagrams. | Standardized View $
ightarrow$ Controller $
ightarrow$ Domain Service $
ightarrow$ Repository pattern across all 6 use cases in Section III. |
| Define clear transaction caps and fraud guardrails for Cash on Delivery (COD). | Established 500,000 VND COD cap; mandatory online gateway payment for higher balances (Q5/A-04). |
| Strengthen CRUD verification matrix coverage for Customer-facing entities. | Completed Section 2.3.1 Customer Actor CRUD Verification Matrix covering `Customer`, `Address`, `Order`, `OrderItem`, `PaymentTransaction`, `Voucher`. |
| Ensure traceability between User Stories and Use Cases. | Populated `Use Case Inventory` and `Traceability Matrix` in Excel Workbook; mapped `US-09` through `US-20` to UC #1, #3, #8, #10, #14, #16. |
