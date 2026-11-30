# Section 1.4: Business Narrative and Assumption Log

**Assigned Author**: Member 1 (Nguyễn Việt Anh — `524H0003`)

---

## 1.4.1 Business Narrative

**Author**: Nguyễn Việt Anh (`524H0003`)

SaigonBite operates delivery-only cloud kitchens ("hubs") in Ho Chi Minh City. Each hub prepares meals for several virtual brands (Phở, Bánh Mì, Salads, Western cuisine) from one shared kitchen, while customers see distinct branded storefronts. Today, orders arrive by phone, Zalo and third-party apps and are transcribed onto paper tickets. This manual chain creates four recurring business problems: (1) dense hubs overload during lunch and dinner while nearby hubs sit idle; (2) menus do not reflect ingredient depletion in real time; (3) shippers are dispatched by chat without auditable custody; and (4) COD cash is reconciled manually at day end, causing financial errors. Foreign tourists face additional barriers because local phone numbers and international cards are not consistently supported.

The proposed Online Food Delivery Hub (OFDH) platform digitalizes the end-to-end process. A customer registers as a local resident (+84 phone OTP) or as a tourist (passport, hotel address, English UI), saves geocoded delivery addresses, builds one cart across brands served by the same hub, and checks out with a single voucher and a payment method matched to their customer type. At checkout the platform checks hub load, calculates distance-based delivery fees, enforces the COD cap, and persists the order with locked financials. The kitchen display system routes station tickets, tracks preparation, and toggles stockouts. Ready orders are assigned to nearby shippers, collected using a QR rack scan, delivered with proof of handoff, and reconciled at shift end. Managers receive sales, hub-load and delivery-performance reports. The platform deliberately excludes loyalty points, rider gamification, and third-party marketplace integrations in this iteration.

## 1.4.2 Assumption Log

**Author**: Nguyễn Việt Anh (`524H0003`)

| ID | Assumption | Reason | Q&A ID | Affects |
| :--- | :--- | :--- | :--- | :--- |
| **A-01** | A hub is `BUSY` at 90% active preparation capacity; new orders are redirected to quieter hubs and SaigonBite subsidizes 4,000 VND per extra km plus a 3% overall discount. | Prevents kitchen overload while protecting customer experience. | Q2 | UC #3, UC #8 |
| **A-02** | Customers may cancel free of charge only while the order is `PLACED`; app cancellation is disabled once `PREPARING`. | Avoids food waste after ingredients are used. | Q3 | UC #3, UC #8 |
| **A-03** | At most one voucher per order; discount applies to food subtotal only, never delivery fees. | Protects margin and matches case-study constraint. | Q4 | UC #3 |
| **A-04** | Local customers use domestic gateways (VNPay/MoMo); tourists use international 3D-Secure gateways; COD is available to both but capped at 500,000 VND. | Seamless payment for both user types with controlled cash exposure. | Q4 | UC #1, UC #3 |
| **A-05** | Shippers must reconcile collected COD with hub managers at shift end; unreconciled shippers cannot accept new shifts. | Prevents cash leakage and improves financial accuracy. | Q5 | UC #10, UC #16 |
| **A-06** | Unavailable items remain visible with an "Out of Stock" badge instead of being hidden. | Prevents confusion when customers compare menus across visits. | Q5 | UC #3, UC #14 |
| **A-07** | Failed deliveries are flagged `FAILED_DELIVERY` for customer support; payment disputes are resolved by support with refund or payment-option switch. | Establishes clear handling for real-life delivery failures. | Q5 | UC #10, UC #16 |

## 1.4.3 Client Q&A Summary

**Author**: Nguyễn Việt Anh (`524H0003`)

| Q ID | Question (abridged) | Why It Matters | Team Proposed Answer |
| :--- | :--- | :--- | :--- |
| **Q1** | Maximum delivery distance and exact fee formula? | Case study omits radius, base fee and per-km rate. | 10 km radius; 15,000 VND base + 5,000 VND/km. |
| **Q2** | What threshold marks a hub `BUSY`, and what incentive applies? | "Busy-kitchen" and "quiet-kitchen" rules lack figures. | 90% capacity; reroute with 4,000 VND/km subsidy and 3% discount. |
| **Q3** | When does self-cancellation close? | "Early enough" is ambiguous and causes food waste. | Only while status is `PLACED`. |
| **Q4** | Voucher scope and international payment surcharge? | Stacking and fee coverage are undefined. | One voucher, food only; gateway fees absorbed by SaigonBite. |
| **Q5** | Stockout badge, failed delivery and COD reconciliation procedures? | Manual handling causes errors and disputes. | Badge, `FAILED_DELIVERY` flag, mandatory shift-end reconciliation. |

*Source: `TeamF8_Proposal_for_SaigonBite-1.pdf` (Sections 2.4–2.5) and workbook `Assumption Log` / `Client Q&A` sheets.*
