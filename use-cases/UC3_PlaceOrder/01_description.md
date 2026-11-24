# UC #3: Place an Order — Fully Developed Use Case Description

**Assigned Author**: Nguyễn Việt Anh (`524H0003`)  
**Functional Group**: (a) Customer Ordering Flow  
**Report Section**: Section II (2.2.2)  
**Video Presentation Topic**: Part 3 Target

---

## 1. Use Case Overview

| Attribute | Detail |
| :--- | :--- |
| **Use Case ID** | UC #3 |
| **Use Case Name** | Place an Order (Pricing, Vouchers, Payment) |
| **Primary Actor** | Customer (Local / Tourist) |
| **Secondary Actors** | Payment Gateway (Domestic / International), Hub Capacity Service |
| **Trigger** | Authenticated customer with at least one address proceeds to checkout |
| **Preconditions** | - Customer account state = `ACTIVE`<br>- At least one delivery address exists<br>- Selected hub has active capacity < 90%<br>- Cart contains at least one item from brands within same hub |
| **Postconditions (Success)** | - `Order` created with state `PLACED`<br>- `PaymentTransaction` recorded (authorized or COD pending)<br>- `OrderItem` records linked to order<br>- Voucher usage recorded (if applied)<br>- Kitchen prep tickets generated (UC #8) |
| **Postconditions (Failure)** | - No order created<br>- Cart preserved for retry<br>- Error message displayed |

---

## 2. Actors & Goals

| Actor | Goal |
| :--- | :--- |
| **Customer** | Build multi-brand cart, apply voucher, select payment, place order |
| **Payment Gateway (Domestic)** | Process 3D-Secure VNĐ payments for local customers |
| **Payment Gateway (International)** | Process 3D-Secure USD/VNĐ payments for tourist customers |
| **Hub Capacity Service** | Validate hub active order count < 90% threshold |

---

## 3. Normal Flow — Place an Order

| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer views menu, adds items from multiple brands (same hub) to cart | System validates all items belong to same hub, updates cart |
| 2 | Customer proceeds to checkout | System displays address selector (default pre-selected), shows cart summary |
| 3 | Customer selects/confirms delivery address | System calculates distance from hub to address |
| 4 | System computes delivery fee | Fee = 15,000 VND base + 5,000 VND × distance(km), displays breakdown |
| 5 | Customer enters voucher code (optional) | System validates voucher: active, not expired, applicable to brands in cart, applies to **food subtotal only** |
| 6 | System displays final price breakdown | Food Subtotal + Delivery Fee - Voucher Discount = Total |
| 7 | Customer selects payment method | System shows options: COD (if total ≤ 500,000 VND), Domestic Gateway, International Gateway |
| 8 | Customer confirms order | System checks hub capacity (< 90%) |
| 9 | Hub capacity OK | System creates `Order` (state: `AWAITING_PAYMENT`), `OrderItem`s, `PaymentTransaction` (pending) |
| 10 | **If COD**: System sets payment status `COD_PENDING`, transitions order to `PLACED` | Order confirmed, prep tickets generated for kitchen |
| 11 | **If Online**: System redirects to selected Payment Gateway | Customer completes 3D-Secure authentication |
| 12 | Payment Gateway returns success | System updates `PaymentTransaction` to `AUTHORIZED`, transitions order to `PLACED` |
| 13 | Payment Gateway returns failure | System updates `PaymentTransaction` to `FAILED`, order remains `AWAITING_PAYMENT`, customer can retry |

**Alternative Flow 8a — Hub at Capacity (≥ 90%)**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 8a.1 | Hub active orders ≥ 90% threshold | System displays "Hub busy, please try again later or choose pickup" |
| 8a.2 | Customer chooses pickup | System creates order with `fulfillment_type = PICKUP`, no delivery fee |
| 8a.3 | Customer waits / retries later | Return to step 8 |

**Alternative Flow 5a — Voucher Invalid**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 5a.1 | Voucher code invalid/expired/not applicable | System displays "Invalid voucher", keeps original price |
| 5a.2 | Customer removes voucher or enters another | Return to step 5 |

**Alternative Flow 7a — COD Cap Exceeded**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 7a.1 | Order total > 500,000 VND, customer selects COD | System hides COD option, displays "COD limited to 500,000 VND. Please choose online payment." |

---

## 4. Exception Flows

| ID | Exception Condition | System Response |
| :--- | :--- | :--- |
| **E1** | Network timeout during payment gateway redirect | Preserve order in `AWAITING_PAYMENT`, allow retry from order history |
| **E2** | Payment gateway service unavailable | Display "Payment service temporarily unavailable", offer COD if eligible |
| **E3** | Item becomes unavailable during checkout (stockout) | Remove item from cart, recalculate, notify customer "Item no longer available" |
| **E4** | Hub capacity changes between check and order creation | Use optimistic locking; if capacity exceeded, rollback and show Alternative 8a |
| **E5** | Voucher applied but usage limit reached | Revert voucher, recalculate total, notify "Voucher fully redeemed" |
| **E6** | Customer session expires during checkout | Preserve cart, redirect to login, restore checkout on re-auth |

---

## 5. Business Rules

| Rule ID | Description |
| :--- | :--- |
| **BR-10** | All cart items must originate from brands within the **same hub**. |
| **BR-11** | Delivery fee = 15,000 VND base + 5,000 VND per km (hub to address). |
| **BR-12** | Only **one voucher** per order; discount applies **strictly to food subtotal** (not delivery fee). |
| **BR-13** | Voucher must be active, not expired, applicable to at least one brand in cart. |
| **BR-14** | Hub capacity check: reject new orders if active orders ≥ 90% of hub capacity. |
| **BR-15** | COD available only for orders ≤ 500,000 VND total. |
| **BR-16** | Domestic customers → Domestic Payment Gateway (3D-Secure VNĐ). |
| **BR-17** | Tourist customers → International Payment Gateway (3D-Secure). |
| **BR-18** | Order state progression: `BUILDING_CART` → `PRICED` → `AWAITING_PAYMENT` → `PLACED`. |
| **BR-19** | Payment transaction states: `PENDING` → `AUTHORIZED` / `FAILED` / `COD_PENDING` → `COD_COLLECTED`. |

---

## 6. Data Dictionary (Key Fields)

| Entity | Field | Type | Constraints |
| :--- | :--- | :--- | :--- |
| `Order` | `order_id` | UUID | PK, Not Null |
| `Order` | `customer_id` | UUID | FK → Customer, Not Null |
| `Order` | `hub_id` | UUID | FK → Hub, Not Null |
| `Order` | `fulfillment_type` | Enum | `DELIVERY` \| `PICKUP` |
| `Order` | `order_state` | Enum | `BUILDING_CART`, `PRICED`, `AWAITING_PAYMENT`, `PLACED`, `CANCELLED` |
| `Order` | `food_subtotal` | Decimal(12,2) | Not Null, ≥ 0 |
| `Order` | `delivery_fee` | Decimal(12,2) | Not Null, ≥ 0 |
| `Order` | `voucher_discount` | Decimal(12,2) | Default 0 |
| `Order` | `total_amount` | Decimal(12,2) | Not Null, = food_subtotal + delivery_fee - voucher_discount |
| `Order` | `delivery_address_id` | UUID | FK → Address (nullable for pickup) |
| `Order` | `distance_km` | Decimal(5,2) | Not Null (for delivery) |
| `Order` | `created_at` | DateTime | Not Null |
| `OrderItem` | `order_item_id` | UUID | PK, Not Null |
| `OrderItem` | `order_id` | UUID | FK → Order, Not Null |
| `OrderItem` | `menu_item_id` | UUID | FK → MenuItem, Not Null |
| `OrderItem` | `brand_id` | UUID | FK → VirtualBrand, Not Null |
| `OrderItem` | `quantity` | Integer | Not Null, > 0 |
| `OrderItem` | `unit_price` | Decimal(12,2) | Not Null |
| `OrderItem` | `line_total` | Decimal(12,2) | = quantity × unit_price |
| `PaymentTransaction` | `transaction_id` | UUID | PK, Not Null |
| `PaymentTransaction` | `order_id` | UUID | FK → Order, Not Null |
| `PaymentTransaction` | `payment_method` | Enum | `COD` \| `DOMESTIC_GATEWAY` \| `INTERNATIONAL_GATEWAY` |
| `PaymentTransaction` | `amount` | Decimal(12,2) | Not Null |
| `PaymentTransaction` | `transaction_state` | Enum | `PENDING`, `AUTHORIZED`, `FAILED`, `COD_PENDING`, `COD_COLLECTED` |
| `PaymentTransaction` | `gateway_transaction_id` | String | Nullable (for online) |
| `PaymentTransaction` | `created_at` | DateTime | Not Null |
| `Voucher` | `voucher_id` | UUID | PK, Not Null |
| `Voucher` | `code` | String(50) | Unique, Not Null |
| `Voucher` | `discount_type` | Enum | `PERCENTAGE` \| `FIXED_AMOUNT` |
| `Voucher` | `discount_value` | Decimal(12,2) | Not Null |
| `Voucher` | `applicable_brand_ids` | UUID[] | Not Null |
| `Voucher` | `max_usage` | Integer | Not Null |
| `Voucher` | `current_usage` | Integer | Default 0 |
| `Voucher` | `valid_from` | DateTime | Not Null |
| `Voucher` | `valid_until` | DateTime | Not Null |

---

## 7. Related Use Cases

| Relationship | Use Case |
| :--- | :--- |
| **<<include>>** | UC #1: Register Customer (prerequisite for authenticated checkout) |
| **<<include>>** | UC #8: Prepare Order (kitchen prep tickets generated on PLACED) |
| **<<include>>** | UC #10: Deliver Order (shipper dispatch triggered on PLACED) |
| **<<extend>>** | UC #14: Manage Brands Catalog (brand manager views order analytics) |
| **<<extend>>** | UC #16: Produce Management Reports (order data feeds reports) |

---

*Document Version: 1.0*  
*Author: Nguyễn Việt Anh (`524H0003`)*  
*Date: 2026-11-15*