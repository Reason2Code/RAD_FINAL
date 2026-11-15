# Use Case #10: Deliver an Order (Shipper Dispatch, Custody & COD)

## Fully Developed Use Case Description

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Target Subsystem**: Delivery Dispatch & Shipper Mobile App  
**Presentation Topic**: Primary presentation demonstration for Part 3  
**Report Section**: Section II (2.2.4)

---

### Use Case Metadata Table

| Element | Specification |
| :--- | :--- |
| **Use Case Name** | Deliver an Order |
| **Use Case ID** | `UC-10` (Mapped from `US-13`, `US-14`, `US-15` in Product Backlog) |
| **Primary Actor** | Contract Delivery Shipper |
| **Secondary Actor(s)** | End Customer, Hub Operations Staff, Central Dispatch Engine, Shift Cashier |
| **Stakeholders** | • **Customer**: Expects hot food delivered safely within promised SLA (<30 mins) with masked phone contact.<br>• **Shipper**: Wants automated dispatch, verified bag custody, and fair COD cash balancing.<br>• **SaigonBite Finance**: Mandates that collected COD cash is balanced with zero discrepancy under the 500,000 VND cap. |
| **Triggering Event** | Order is packaged into a thermal bag, placed in a staging rack, and set to `READY_FOR_PICKUP`. |
| **Trigger Type** | System State Event (Order Status = `READY_FOR_PICKUP`) & Proximity Geofence Trigger |
| **Preconditions** | 1. Order status is `READY_FOR_PICKUP` with an assigned rack slot (e.g. `RACK-A03`).<br>2. Shipper is logged into the SaigonBite Driver app, online, and within a 3.0 km radius of the hub.<br>3. Shipper's unremitted COD cash balance is below the statutory threshold (500,000 VND cap). |
| **Postconditions** | 1. Order status updated to `DELIVERED`.<br>2. Delivery timestamp and digital signature/OTP recorded.<br>3. For COD orders, collected cash balance is credited to Shipper's daily ledger.<br>4. Customer and Shipper rating prompts triggered in mobile applications. |

---

### Flow of Activities (Actor vs. System)

| Step | Actor Action (Shipper / Customer) | Step | System Response (Platform & Shipper App) |
| :---: | :--- | :---: | :--- |
| **1** | Shipper receives a proximity dispatch push notification on the mobile app detailing pickup hub, estimated distance, delivery fee earning, and payment type. | **2** | System locks the dispatch offer for 30 seconds to prevent competing assignments. |
| **3** | Shipper taps **"Accept Delivery Job"**. | **4** | System transitions `DeliveryAssignment` state to `ACCEPTED`, updates order tracking for the customer, and provides turn-by-turn navigation to the hub. |
| **5** | Shipper arrives at the hub pickup bay and navigates to the assigned staging rack slot (`RACK-A03`). | **6** | System displays order bag barcode prompt and verifies driver location inside the hub geofence. |
| **7** | Shipper uses the app camera to scan the QR barcode on the thermal bag. | **8** | System validates QR hash against `orderId`, confirms bag custody handoff, updates order status to `PICKED_UP_IN_TRANSIT`, frees up `RACK-A03`, and transmits live GPS tracking to the customer app. |
| **9** | Shipper drives to the customer address (e.g. Apartment Lobby, District 1) and taps **"Arrived at Destination"**. | **10** | System sends automated push alert and SMS notification to the customer with delivery pin. |
| **11** | Shipper meets the customer, verifies the customer name, collects payment (if COD), and collects digital customer signature on screen. | **12** | System validates cash collected against order total, records digital signature, sets order status to `DELIVERED`, logs cash in the Shipper's ledger, and concludes the delivery job. |

---

### Exception Conditions & Alternative Flows

* **3a. Shipper Rejects or Ignores Dispatch (Timeout)**:
  * 3a.1. Countdown timer reaches 30 seconds without acceptance.
  * 3a.2. System cancels the offer for this shipper and cascades the dispatch job to the next nearest idle driver within radius.
* **7a. QR Code Custody Mismatch (Wrong Bag Scanned)**:
  * 7a.1. Shipper mistakenly scans a bag from slot `RACK-A02`.
  * 7a.2. App sounds an error buzzer: *"Incorrect Package: Order #SB-8921 scanned. Please scan Order #SB-8924 in Slot A03"*.
  * 7a.3. System prevents status transition until the correct barcode is verified.
* **11a. Customer Unreachable / Failed Delivery**:
  * 11a.1. Shipper calls the masked customer number 3 times over 10 minutes with no answer.
  * 11a.2. Shipper taps **"Report Customer Unreachable"**, enters notes, and takes a photo proof of the building entrance.
  * 11a.3. System transitions state to `FAILED_DELIVERY`, instructs driver to return package to the hub manager, and charges 15,000 VND base fee to customer account.
* **11b. COD Cash Dispute / Refusal to Pay**:
  * 11b.1. Customer claims they selected prepaid online or disputes bill surcharge.
  * 11b.2. Driver shows digital receipt on screen showing `Mode: COD` and exact total.
  * 11b.3. If customer refuses cash handoff, driver does not release food, taps **"COD Refusal"**, and aborts delivery.
