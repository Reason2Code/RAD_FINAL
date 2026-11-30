# UC #1: Register Customer & Manage Addresses — Fully Developed Use Case Description

**Assigned Author**: Nguyễn Việt Anh (`524H0003`)  
**Functional Group**: (c) Office / Admin Management with full CRUD  
**Report Section**: Section II (2.2.1)

---

## 1. Use Case Overview

| Attribute | Detail |
| :--- | :--- |
| **Use Case ID** | UC #1 |
| **Use Case Name** | Register Customer & Manage Addresses |
| **Primary Actor** | Customer (Local / Tourist) |
| **Secondary Actors** | OTP Gateway (SMS), Passport Verification Service |
| **Trigger** | Customer opens app and initiates registration or address management |
| **Preconditions** | - App is installed and launched<br>- Network connectivity available<br>- OTP Gateway service operational |
| **Postconditions (Success)** | - Customer account created with state `ACTIVE`<br>- At least one delivery address saved<br>- Customer can proceed to place orders |
| **Postconditions (Failure)** | - No account created or address saved<br>- Error message displayed to customer |

---

## 2. Actors & Goals

| Actor | Goal |
| :--- | :--- |
| **Local Customer** | Register with Vietnamese phone number (+84), verify via OTP, manage delivery addresses |
| **Tourist Customer** | Register with passport number and hotel address, manage delivery addresses |
| **OTP Gateway** | Deliver 6-digit OTP code via SMS to Vietnamese phone numbers |
| **Passport Verification Service** | Validate passport format and hotel address for tourist registration |

---

## 3. Normal Flow — Local Customer Registration (+84 Phone OTP)

| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer selects "Register as Local Resident" | System displays phone input field with +84 prefix |
| 2 | Customer enters phone number (e.g., 0901234567) | System validates format (10 digits, starts with 0) |
| 3 | Customer taps "Send OTP" | System generates 6-digit OTP, sends via OTP Gateway, starts 5-minute timer, transitions account state to `PENDING_OTP` |
| 4 | Customer receives SMS and enters 6-digit OTP | System verifies OTP matches and timer not expired |
| 5 | OTP valid | System creates `Customer` record (type: `LocalCustomer`), sets state to `ACTIVE`, generates JWT auth token |
| 6 | System displays address management screen | Customer can add delivery addresses (see Section 5) |

**Alternative Flow 3a — OTP Expired / Invalid**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 3a.1 | Customer enters wrong OTP or timer expires | System displays "Invalid or expired OTP. Resend?" |
| 3a.2 | Customer taps "Resend OTP" | System generates new OTP, resets timer, resends via SMS (max 3 attempts) |
| 3a.3 | Max attempts exceeded | System locks registration for 15 minutes, displays cooldown message |

---

## 4. Normal Flow — Tourist Customer Registration (Passport + Hotel)

| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer selects "Register as Tourist" | System displays passport number and hotel address fields |
| 2 | Customer enters passport number and hotel name/address | System validates passport format (alphanumeric, 6-12 chars) and hotel address non-empty |
| 3 | Customer taps "Register" | System calls Passport Verification Service |
| 4 | Verification successful | System creates `Customer` record (type: `TouristCustomer`), sets state to `ACTIVE`, generates JWT auth token |
| 5 | System displays address management screen | Customer can add delivery addresses (see Section 5) |

**Alternative Flow 3a — Passport Verification Failed**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 3a.1 | Passport format invalid or service unavailable | System displays "Unable to verify passport. Please check details or contact support." |
| 3a.2 | Customer corrects and retries | Return to step 2 |

---

## 5. Normal Flow — Delivery Address Management (CRUD)

### 5.1 Create Address
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer taps "Add New Address" | System displays address form (Label, Street, Ward, District, City, Lat/Lng optional) |
| 2 | Customer fills form and taps "Save" | System validates required fields, geocodes address, saves `Address` linked to `Customer`, sets as default if first address |

### 5.2 Read Addresses
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer opens "My Addresses" | System retrieves and displays all `Address` records for current `Customer` with default badge |

### 5.3 Update Address
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer taps edit icon on an address | System displays pre-filled form |
| 2 | Customer modifies fields and taps "Save" | System validates, updates `Address` record, re-geocodes if street/ward/district changed |

### 5.4 Delete / Archive Address
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 1 | Customer taps delete icon on an address | System shows confirmation dialog |
| 2 | Customer confirms | System soft-deletes `Address` (sets `deleted_at` timestamp), removes from active list |
| 3 | If deleted address was default | System promotes next most recent address as default |

**Alternative Flow 5.4a — Cannot Delete Last Address**
| Step | Actor Action | System Response |
| :---: | :--- | :--- |
| 5.4a.1 | Customer attempts to delete only address | System blocks deletion, displays "You must have at least one delivery address to place orders." |

---

## 6. Exception Flows

| ID | Exception Condition | System Response |
| :--- | :--- | :--- |
| **E1** | Network timeout during OTP send | Display "Network error. Please check connection and retry." with retry button |
| **E2** | OTP Gateway service unavailable | Display "Verification service temporarily unavailable. Try again in a few minutes." |
| **E3** | Duplicate phone number (already registered) | Display "This phone number is already registered. Please login or use forgot password." |
| **E4** | Duplicate passport number (already registered) | Display "This passport is already registered. Please login." |
| **E5** | Geocoding service fails for address | Save address without coordinates, flag for manual review, display "Address saved. Delivery fee may be estimated." |
| **E6** | Customer account suspended (`SUSPENDED` state) | Block login/registration, display "Your account has been suspended. Contact support." |

---

## 7. Business Rules

| Rule ID | Description |
| :--- | :--- |
| **BR-01** | Local customers must use Vietnamese phone numbers (+84 format). |
| **BR-02** | OTP is 6 digits, valid for 5 minutes, maximum 3 resend attempts per registration. |
| **BR-03** | Tourist customers must provide valid passport number and hotel address. |
| **BR-04** | A customer must have at least one active delivery address to place an order. |
| **BR-05** | Only one address can be marked as default at a time. |
| **BR-06** | Deleted addresses are soft-deleted (archived) for order history integrity. |
| **BR-07** | Customer account states: `PENDING_OTP` → `ACTIVE` → `SUSPENDED`. |
| **BR-08** | Suspended accounts cannot place orders or modify addresses. |

---

## 8. Data Dictionary (Key Fields)

| Entity | Field | Type | Constraints |
| :--- | :--- | :--- | :--- |
| `Customer` | `customer_id` | UUID | PK, Not Null |
| `Customer` | `customer_type` | Enum | `LocalCustomer` \| `TouristCustomer` |
| `Customer` | `phone_number` | String(15) | Unique, Not Null (Local only), Format: +84xxxxxxxxx |
| `Customer` | `passport_number` | String(20) | Unique, Not Null (Tourist only) |
| `Customer` | `hotel_address` | String(255) | Not Null (Tourist only) |
| `Customer` | `account_state` | Enum | `PENDING_OTP`, `ACTIVE`, `SUSPENDED` |
| `Customer` | `created_at` | DateTime | Not Null |
| `Address` | `address_id` | UUID | PK, Not Null |
| `Address` | `customer_id` | UUID | FK → Customer, Not Null |
| `Address` | `label` | String(50) | Not Null (e.g., "Home", "Office", "Hotel") |
| `Address` | `street` | String(255) | Not Null |
| `Address` | `ward` | String(100) | Not Null |
| `Address` | `district` | String(100) | Not Null |
| `Address` | `city` | String(100) | Not Null |
| `Address` | `latitude` | Decimal(10,8) | Nullable |
| `Address` | `longitude` | Decimal(11,8) | Nullable |
| `Address` | `is_default` | Boolean | Default: False |
| `Address` | `deleted_at` | DateTime | Nullable (soft delete) |

---

## 9. Related Use Cases

| Relationship | Use Case |
| :--- | :--- |
| **<<include>>** | UC #3: Place an Order (requires active customer with address) |
| **<<extend>>** | UC #14: Manage Brands Catalog (admin can view customer analytics) |

---

*Document Version: 1.0*  
*Author: Nguyễn Việt Anh (`524H0003`)*  
*Date: 2026-11-15*