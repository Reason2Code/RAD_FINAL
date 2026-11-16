# Use Case #8: Prepare an Order and Mark Ready (Kitchen KDS)

## Fully Developed Use Case Description

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Functional Group**: (b) Kitchen & Shipper Fulfillment Flow  
**Target Subsystem**: Kitchen Display System (KDS) & Hub Fulfillment Operations  
**Report Section**: Section II (2.2.3)

---

### Use Case Metadata Table

| Element | Specification |
| :--- | :--- |
| **Use Case Name** | Prepare an Order and Mark Ready |
| **Use Case ID** | `UC-08` (Mapped from `US-11` & `US-12` in Product Backlog) |
| **Primary Actor** | Hub Kitchen Staff (Station Cooks, Assembly & Packaging Staff) |
| **Secondary Actor(s)** | Hub Operations Manager, Contract Shipper, Platform Dispatch Engine |
| **Stakeholders** | • **Customer**: Expects accurate preparation without missing dishes, within 15–20 minutes.<br>• **Brand Partners**: Rely on faithful execution of standardized recipes across virtual brands.<br>• **Delivery Shippers**: Need orders bagged, sealed, and racked promptly to avoid idle waiting. |
| **Triggering Event** | Customer payment is authorized and the order status is set to `CONFIRMED`. |
| **Trigger Type** | External (Customer order submission) & System State (Status = `CONFIRMED`) |
| **Preconditions** | 1. Order status is `CONFIRMED` and routed to the target Hub (e.g. District 1 Central Hub).<br>2. Kitchen Display System (KDS) touch terminals at cooking stations are online and logged in.<br>3. Hub has active staging rack slots available for pickup staging. |
| **Postconditions** | 1. All ordered items are cooked and verified across specialized stations.<br>2. All dishes are assembled into a tamper-evident insulated thermal bag.<br>3. Package is placed into an assigned staging rack slot (e.g. `RACK-A03`).<br>4. Order status updated to `READY_FOR_PICKUP`.<br>5. Proximity Shipper Dispatch Engine is triggered with pickup rack code. |

---

### Flow of Activities (Actor vs. System)

| Step | Actor Action (Kitchen Staff) | Step | System Response (KDS & Fulfillment Engine) |
| :---: | :--- | :---: | :--- |
| **1** | Station Cook (e.g. Broth Station) logs into the station touch monitor and views the incoming queue. | **2** | System filters and displays pending `PrepTicket` records routed to that station, sorted by order confirmation timestamp and preparation urgency. |
| **3** | Cook taps **"Start Preparation"** on a prep ticket for a specific dish (e.g. 2x Pho Bo Dac Biet). | **4** | System updates `PrepTicket` status to `IN_PREPARATION`, sets `startTime`, and updates parent `Order` status to `PREPARING`. |
| **5** | Cook finishes preparing the dish, places it on the central pass-through counter, and taps **"Mark Cooked"**. | **6** | System updates `PrepTicket` status to `COOKED`, records `readyTime`, and sounds a visual/audible alert on the central Assembly Station KDS screen. |
| **7** | Assembly Staff checks the order aggregation screen, verifying that all parallel station tickets for the order (Broth, Grill, Assembly) are `COOKED`. | **8** | System confirms 100% item completion, generates a consolidated packing slip, and displays packing verification checklist. |
| **9** | Assembly Staff packs all brand containers, condiments, and cutlery into an insulated SaigonBite thermal bag, sealing it with a tamper-evident barcode sticker. | **10** | System prompts Assembly Staff to assign a staging rack slot. |
| **11** | Assembly Staff scans the bag barcode and scans/enters an empty staging rack slot (e.g. `RACK-A03`). | **12** | System updates `Order` status to `READY_FOR_PICKUP`, records `rackCode = "RACK-A03"`, archives prep tickets, and publishes a dispatch event to notify the assigned Shipper. |

---

### Exception Conditions & Alternative Flows

* **3a. Ingredient Stockout during Prep (Kitchen 86)**:
  * 3a.1. Cook discovers an essential ingredient is depleted (e.g. rare beef slices).
  * 3a.2. Cook taps **"Report Stockout"** on the KDS and selects the affected item.
  * 3a.3. System sets `MenuItem.isAvailable = false` across all virtual brands offering that dish to prevent new incoming orders.
  * 3a.4. System immediately alerts the Hub Operations Manager to either approve a substitute recipe or notify Customer Support to initiate customer contact.
* **7a. Quality Inspection Failure / Dropped Dish**:
  * 7a.1. Assembly Staff notices a spilled soup container or damaged packaging during consolidation.
  * 7a.2. Staff taps **"Remake Item"** on the assembly console.
  * 7a.3. System automatically generates a high-priority rush `PrepTicket` to the respective station with an audible urgent chime.
* **11a. Staging Rack Full**:
  * 11a.1. All physical rack slots in the primary bay are occupied.
  * 11a.2. System instructs Assembly Staff to assign an overflow buffer slot (e.g. `OVERFLOW-02`) and sends an expedited push alert to shippers in transit.
