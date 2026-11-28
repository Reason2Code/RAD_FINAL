# Section 5.1: Test Plan and Test Cases for UC #1 & UC #3

**Assigned Author**: Nguyễn Việt Anh (`524H0003`) — Customer Experience Lead  
**Report Section**: Section V (5.1)  
**Source**: Post-conditions from Use Case Descriptions (Section 2.2.1, 2.2.2)

---

## 5.1.1 Test Plan Overview

| Attribute | Detail |
|-----------|--------|
| **Test Scope** | UC #1: Register Customer & Manage Addresses, UC #3: Place an Order |
| **Test Approach** | Black-box functional testing derived from post-conditions; positive, negative, and boundary test cases |
| **Test Environment** | Development: SQLite + FastAPI + React; Staging: PostgreSQL + Docker Compose |
| **Test Data** | Sample customers (local + tourist), addresses, hubs, brands, menu items, vouchers |
| **Pass Criteria** | All test cases pass; no critical/major defects; performance < 1.5s for pricing/capacity checks |
| **Traceability** | Each test case maps to specific post-condition and requirement ID |

---

## 5.1.2 UC #1: Register Customer & Manage Addresses — Test Cases

### Post-Conditions (from Section 2.2.1)
- **PC-1.1**: Customer account created with state `ACTIVE`
- **PC-1.2**: At least one delivery address saved
- **PC-1.3**: Customer can proceed to place orders
- **PC-1.4 (Failure)**: No account created or address saved; error message displayed

### Test Case Table

| TC ID | Test Case Name | Preconditions | Test Steps | Expected Result | Post-Condition | Priority | Status |
|-------|----------------|---------------|------------|-----------------|----------------|----------|--------|
| **TC-01** | Local Customer Registration - Valid Phone OTP | App installed, network available, OTP gateway operational | 1. Select "Register as Local Resident"<br>2. Enter valid +84 phone (e.g., 0901234567)<br>3. Tap "Send OTP"<br>4. Enter correct 6-digit OTP within 5 min | Account created, state = `ACTIVE`, JWT token returned, redirected to address management | PC-1.1, PC-1.2 | High | ⬜ Not Run |
| **TC-02** | Local Customer Registration - Invalid OTP | Same as TC-01 | 1-3. Same as TC-01<br>4. Enter wrong OTP | Error "Invalid or expired OTP", resend option shown (max 3 attempts) | PC-1.4 | High | ⬜ Not Run |
| **TC-03** | Local Customer Registration - OTP Expired | Same as TC-01 | 1-3. Same as TC-01<br>4. Wait 5+ minutes, enter OTP | Error "Invalid or expired OTP", resend option shown | PC-1.4 | Medium | ⬜ Not Run |
| **TC-04** | Local Customer Registration - Max Resend Attempts | Same as TC-01 | 1-3. Same as TC-01<br>4. Request resend 3 times with wrong OTP | Account locked for 15 min, cooldown message displayed | PC-1.4 | Medium | ⬜ Not Run |
| **TC-05** | Local Customer Registration - Duplicate Phone | Existing local customer with same phone | 1. Select "Register as Local Resident"<br>2. Enter existing phone number | Error "This phone number is already registered" | PC-1.4 | High | ⬜ Not Run |
| **TC-06** | Tourist Customer Registration - Valid Passport | App installed, network available | 1. Select "Register as Tourist"<br>2. Enter valid passport (A12345678) and hotel address<br>3. Tap "Register" | Account created, state = `ACTIVE`, JWT token returned, English UI default | PC-1.1, PC-1.2 | High | ⬜ Not Run |
| **TC-07** | Tourist Customer Registration - Invalid Passport | Same as TC-06 | 1-2. Same as TC-06 with invalid passport format | Error "Unable to verify passport" | PC-1.4 | Medium | ⬜ Not Run |
| **TC-08** | Tourist Customer Registration - Duplicate Passport | Existing tourist with same passport | 1. Select "Register as Tourist"<br>2. Enter existing passport number | Error "This passport is already registered" | PC-1.4 | High | ⬜ Not Run |
| **TC-09** | Address CRUD - Create First Address (Auto-Default) | Logged in customer, no existing addresses | 1. Tap "Add New Address"<br>2. Fill form (HOME, street, district)<br>3. Tap "Save" | Address saved, `is_default = true`, geocoded coordinates stored | PC-1.2 | High | ⬜ Not Run |
| **TC-10** | Address CRUD - Create Additional Address | Logged in customer, 1+ existing addresses | 1. Tap "Add New Address"<br>2. Fill form (OFFICE, street, district)<br>3. Tap "Save" | Address saved, `is_default = false`, appears in list | PC-1.2 | High | ⬜ Not Run |
| **TC-11** | Address CRUD - Read Address List | Logged in customer, 2+ saved addresses | 1. Open "My Addresses" | All active addresses displayed with default badge, archived addresses hidden | PC-1.2 | High | ⬜ Not Run |
| **TC-12** | Address CRUD - Update Address | Logged in customer, existing address | 1. Tap edit on address<br>2. Modify street/district<br>3. Tap "Save" | Address updated, re-geocoded, list refreshed | PC-1.2 | High | ⬜ Not Run |
| **TC-13** | Address CRUD - Set Default Address | Logged in customer, 2+ addresses, one default | 1. Tap "Set as Default" on non-default address | Selected address becomes default, previous default cleared | PC-1.2 | High | ⬜ Not Run |
| **TC-14** | Address CRUD - Delete Non-Last Address | Logged in customer, 2+ addresses | 1. Tap delete on non-default address<br>2. Confirm deletion | Address soft-deleted (`deleted_at` set), removed from active list | PC-1.2 | High | ⬜ Not Run |
| **TC-15** | Address CRUD - Delete Last Address Blocked | Logged in customer, only 1 address | 1. Tap delete on only address<br>2. Confirm deletion | Deletion blocked, error "You must have at least one delivery address" | PC-1.4 | High | ⬜ Not Run |
| **TC-16** | Address CRUD - Delete Default with Multiple Addresses | Logged in customer, 2+ addresses, one default | 1. Tap delete on default address<br>2. Confirm deletion | Address archived, next most recent promoted to default | PC-1.2 | Medium | ⬜ Not Run |
| **TC-17** | Address Geolocation - Valid Address Within Radius | Valid HCMC address | 1. Enter address within 10km of hub<br>2. Save | Coordinates stored, `isWithinServiceZone = true` | PC-1.2 | High | ⬜ Not Run |
| **TC-18** | Address Geolocation - Address Outside Radius | Address > 10km from all hubs | 1. Enter distant address<br>2. Save | Address saved, `isWithinServiceZone = false`, warning shown | PC-1.2 | Medium | ⬜ Not Run |
| **TC-19** | Address Geolocation - Geocoding Service Failure | Maps API unavailable | 1. Enter valid address<br>2. Save (geocoding fails) | Address saved without coordinates, flagged for review, fee estimated | PC-1.2 | Medium | ⬜ Not Run |
| **TC-20** | Network Error During OTP Send | Network disconnected | 1. Enter phone, tap "Send OTP"<br>2. Network timeout | Error "Network error. Please check connection and retry." with retry button | PC-1.4 | Medium | ⬜ Not Run |
| **TC-21** | OTP Gateway Service Unavailable | OTP service down | 1. Enter phone, tap "Send OTP" | Error "Verification service temporarily unavailable" | PC-1.4 | Low | ⬜ Not Run |
| **TC-22** | Suspended Account Login Attempt | Customer account state = `SUSPENDED` | 1. Attempt login with suspended credentials | Blocked, error "Your account has been suspended. Contact support." | PC-1.4 | High | ⬜ Not Run |

---

## 5.1.3 UC #3: Place an Order — Test Cases

### Post-Conditions (from Section 2.2.2)
- **PC-3.1**: `Order` created with state `PLACED`
- **PC-3.2**: `PaymentTransaction` recorded (authorized or COD pending)
- **PC-3.3**: `OrderItem` records linked to order
- **PC-3.4**: Voucher usage recorded (if applied)
- **PC-3.5**: Kitchen prep tickets generated (UC #8)
- **PC-3.6 (Failure)**: No order created; cart preserved; error message displayed

### Test Case Table

| TC ID | Test Case Name | Preconditions | Test Steps | Expected Result | Post-Condition | Priority | Status |
|-------|----------------|---------------|------------|-----------------|----------------|----------|--------|
| **TC-23** | Place Order - Local Customer, Domestic Card, No Voucher | Active local customer, 1+ address, cart with items from same hub, hub < 90% capacity | 1. Proceed to checkout<br>2. Select default address<br>3. Verify price breakdown (subtotal + 15k + 5k/km)<br>4. Select domestic card payment<br>5. Complete 3D-Secure<br>6. Confirm order | Order `PLACED`, payment `AUTHORIZED`, hub capacity incremented, prep tickets generated | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-24** | Place Order - Tourist Customer, International Card | Active tourist customer, hotel address, cart with items | 1-3. Same as TC-23<br>4. Select international card payment<br>5. Complete 3D-Secure<br>6. Confirm order | Order `PLACED`, payment `AUTHORIZED`, international gateway used | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-25** | Place Order - COD Eligible (≤ 500k VND) | Active customer, cart total ≤ 500,000 VND | 1-3. Same as TC-23<br>4. Select COD payment<br>5. Confirm order | Order `PLACED`, payment `COD_PENDING`, no gateway redirect | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-26** | Place Order - COD Cap Exceeded (> 500k VND) | Active customer, cart total > 500,000 VND | 1-3. Same as TC-23<br>4. Attempt to select COD | COD option hidden/disabled, message "COD limited to 500,000 VND" | PC-3.6 | High | ⬜ Not Run |
| **TC-27** | Place Order - Hotel Address COD Disabled | Tourist customer, hotel address, any total | 1-3. Same as TC-23<br>4. Attempt to select COD | COD option hidden, message "COD not available for hotel addresses" | PC-3.6 | High | ⬜ Not Run |
| **TC-28** | Place Order - Valid Voucher Applied | Active customer, valid voucher code, meets min spend | 1-3. Same as TC-23<br>4. Enter valid voucher code<br>5. Verify discount on food subtotal only<br>6. Complete payment | Voucher validated, discount applied to food subtotal, usage incremented | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-29** | Place Order - Invalid Voucher (Expired) | Active customer, expired voucher code | 1-3. Same as TC-23<br>4. Enter expired voucher | Error "Invalid voucher", original price maintained | PC-3.6 | Medium | ⬜ Not Run |
| **TC-30** | Place Order - Invalid Voucher (Not Applicable Brands) | Active customer, voucher for different brands | 1-3. Same as TC-23<br>4. Enter voucher for brands not in cart | Error "Invalid voucher", original price maintained | PC-3.6 | Medium | ⬜ Not Run |
| **TC-31** | Place Order - Voucher Usage Limit Reached | Valid voucher, `current_usage = max_usage` | 1-3. Same as TC-23<br>4. Enter fully redeemed voucher | Error "Voucher fully redeemed", original price maintained | PC-3.6 | Medium | ⬜ Not Run |
| **TC-32** | Place Order - Hub Busy, Reroute to Quiet Hub | Primary hub at ≥ 90% capacity, quiet hub has same brands | 1. Proceed to checkout<br>2. System detects busy hub<br>3. Prompt reroute with subsidy (4k/km + 3%)<br>4. Accept reroute<br>5. Complete payment | Order assigned to quiet hub, revised price with subsidy, order `PLACED` | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-33** | Place Order - Hub Busy, Exclusive Brand, Accept Delay | Primary hub at ≥ 90%, brand exclusive to busy hub | 1. Proceed to checkout<br>2. System detects busy hub, no quiet alternative<br>3. Prompt +20 min delay warning<br>4. Accept delay<br>5. Complete payment | Order placed at busy hub, `extra_delay_mins = 20`, order `PLACED` | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-34** | Place Order - Hub Busy, Exclusive Brand, Reject Delay | Same as TC-33 | 1-3. Same as TC-33<br>4. Reject delay | Order not placed, cart preserved, user returns to menu | PC-3.6 | High | ⬜ Not Run |
| **TC-35** | Place Order - Multi-Brand Cart (Same Hub) | Cart with items from 2+ brands at same hub | 1. Add Pho (Brand A) and Banh Mi (Brand B) to cart<br>2. Proceed to checkout | Single order created, items grouped by brand, single delivery fee | PC-3.1 to PC-3.5 | High | ⬜ Not Run |
| **TC-36** | Place Order - Item Stockout During Checkout | Item available at cart, becomes unavailable before payment | 1. Add item to cart<br>2. Proceed to checkout<br>3. Kitchen toggles item to "Out of Stock"<br>4. Attempt to place order | Item removed from cart, price recalculated, notification shown | PC-3.6 | High | ⬜ Not Run |
| **TC-37** | Place Order - Payment Gateway Timeout | Online payment selected, gateway times out | 1-4. Same as TC-23<br>5. Gateway timeout (5 min) | Order remains `AWAITING_PAYMENT`, cart preserved, retry from history | PC-3.6 | Medium | ⬜ Not Run |
| **TC-38** | Place Order - Payment Gateway Failure | Online payment selected, gateway returns failure | 1-4. Same as TC-23<br>5. Gateway returns declined | Payment `FAILED`, order `AWAITING_PAYMENT`, retry or switch to COD | PC-3.6 | High | ⬜ Not Run |
| **TC-39** | Place Order - Payment Gateway Unavailable | Online payment selected, gateway service down | 1-4. Same as TC-23<br>5. Gateway unavailable | Error "Payment service temporarily unavailable", COD offered if eligible | PC-3.6 | Medium | ⬜ Not Run |
| **TC-40** | Place Order - Distance Fee Calculation | Various distances from hub | 1. Set address at 1km, 3km, 5km, 10km<br>2. Verify fee: 15k + 5k × distance | Correct fee calculated at each distance | PC-3.1 | High | ⬜ Not Run |
| **TC-41** | Place Order - Reroute Subsidy Calculation | Rerouted to hub 3km further | 1. Trigger reroute (3km extra)<br>2. Verify subsidy: 4,000 × 3 = 12,000 VND + 3% discount | Subsidy correctly applied to delivery fee and grand total | PC-3.1 | High | ⬜ Not Run |
| **TC-42** | Place Order - Single Voucher Enforcement | Customer tries to apply 2 vouchers | 1. Apply first valid voucher<br>2. Attempt to apply second voucher | Second voucher rejected, "Only one voucher per order" | PC-3.6 | Medium | ⬜ Not Run |
| **TC-43** | Place Order - Session Expiry During Checkout | Customer session expires at payment step | 1. Start checkout<br>2. Wait for session expiry<br>3. Attempt to place order | Redirected to login, cart preserved, checkout restored on re-auth | PC-3.6 | Medium | ⬜ Not Run |
| **TC-44** | Place Order - Optimistic Locking Hub Capacity | Two simultaneous orders at 89% capacity | 1. Two users place orders simultaneously<br>2. Both pass initial capacity check | One order succeeds, second gets capacity error, rolls back | PC-3.1, PC-3.6 | High | ⬜ Not Run |

---

## 5.1.4 Non-Functional Test Cases

| TC ID | Test Case Name | Category | Test Steps | Expected Result | NFR Reference | Priority | Status |
|-------|----------------|----------|------------|-----------------|---------------|----------|--------|
| **TC-NFR-01** | Order Price Calculation Performance | Performance | 1. Simulate 200 concurrent orders/hub<br>2. Measure price calculation response time | 95th percentile < 1.5 seconds | NFR-01 | High | ⬜ Not Run |
| **TC-NFR-02** | Hub Capacity Check Performance | Performance | 1. Simulate 200 concurrent capacity checks<br>2. Measure response time | 95th percentile < 1.5 seconds | NFR-01 | High | ⬜ Not Run |
| **TC-NFR-03** | Menu Availability Query Performance | Performance | 1. Simulate 200 concurrent menu queries<br>2. Measure response time | 95th percentile < 1.5 seconds | NFR-01 | High | ⬜ Not Run |
| **TC-NFR-04** | Language Switching Time | Usability | 1. Switch VI ↔ EN in app<br>2. Measure transition time | < 500 ms | NFR-02 | Medium | ⬜ Not Run |
| **TC-NFR-05** | Password Hashing Verification | Security | 1. Register new customer<br>2. Inspect database password_hash | Argon2 hash, no plaintext | NFR-03 | High | ⬜ Not Run |
| **TC-NFR-06** | Payment Data Tokenization | Security | 1. Complete online payment<br>2. Inspect payment_transactions table | No raw card data, only gateway token | NFR-03 | High | ⬜ Not Run |
| **TC-NFR-07** | PII Masking on Shipper App | Security | 1. Complete delivery<br>2. Check shipper app display | Phone/address masked post-delivery | NFR-03 | High | ⬜ Not Run |
| **TC-NFR-08** | Atomic Inventory Stockout | Data Integrity | 1. Concurrent orders for last item<br>2. Verify only one succeeds | Zero oversell incidents | NFR-04 | High | ⬜ Not Run |
| **TC-NFR-09** | Atomic Hub Capacity Counter | Data Integrity | 1. Concurrent orders at capacity limit<br>2. Verify counter accuracy | Zero capacity exceeded incidents | NFR-04 | High | ⬜ Not Run |
| **TC-NFR-10** | Layer Separation Compliance | Architecture | 1. Static analysis of codebase<br>2. Check View→Controller→Domain→Repository | No cross-layer dependencies | NFR-05 | High | ⬜ Not Run |

---

## 5.1.5 Test Execution Summary Template

| Test Cycle | Date | Executed By | Total Cases | Passed | Failed | Blocked | Pass Rate | Notes |
|------------|------|-------------|-------------|--------|--------|---------|-----------|-------|
| Sprint 2 - Cycle 1 | | 524H0003 | 44 | | | | | |
| Sprint 2 - Cycle 2 | | 524H0003 | 44 | | | | | |
| Sprint 3 - Final | | 524H0003 | 44 | | | | | |

---

## 5.1.6 Defect Tracking Template

| Defect ID | Test Case | Description | Severity | Status | Fixed In Build | Verified By |
|-----------|-----------|-------------|----------|--------|----------------|-------------|
| DEF-001 | | | Critical/Major/Minor | Open/Fixed/Verified | | |
| DEF-002 | | | | | | |

---

## 5.1.7 Traceability Matrix: Requirements → Test Cases

| Requirement ID | UC #1 Test Cases | UC #3 Test Cases | NFR Test Cases |
|----------------|------------------|------------------|----------------|
| FR-01 | TC-01 to TC-05 | | |
| FR-02 | TC-06 to TC-08 | | |
| FR-03 | TC-09 to TC-16 | | |
| FR-04 | TC-17 to TC-19 | | |
| FR-05 | | TC-35 | |
| FR-06 | | TC-32 to TC-34 | |
| FR-07 | | TC-23 to TC-27, TC-40, TC-41 | |
| FR-08 | | TC-28 to TC-31, TC-42 | |
| FR-09 | | TC-24 to TC-27 | |
| FR-10 | | TC-23 to TC-27 | |
| NFR-01 | | | TC-NFR-01 to TC-NFR-03 |
| NFR-02 | | | TC-NFR-04 |
| NFR-03 | | | TC-NFR-05 to TC-NFR-07 |
| NFR-04 | | | TC-NFR-08 to TC-NFR-09 |
| NFR-05 | | | TC-NFR-10 |

---

*Document Version: 1.0*  
*Author: Nguyễn Việt Anh (`524H0003`)*  
*Date: 2026-11-28*