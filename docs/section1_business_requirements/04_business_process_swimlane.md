# Section 1.5 & 1.6: Business Process Flowchart & Swim-lane Activity Diagram

**Author**: Member 1 (Nguyễn Việt Anh — `524H0003`) & Member 2 (`524H0023`)

---

## 1. Cross-Functional 5-Lane Swimlane Diagram

```mermaid
flowchart TD
    subgraph CustomerLane["Customer Lane"]
        C_Start(["Start: Customer Opens App"])
        C_Cart["Select Hub & Combine Dishes\nacross Virtual Brands"]
        C_Checkout["Apply Voucher & Select Payment Mode\n(Domestic Gateway vs Tourist Card vs COD)"]
        C_Place["Confirm & Submit Order"]
        C_Wait["Track Live Order Progress in App"]
        C_Receive["Receive Food Package at Door / Lobby"]
        C_End(["Order Fulfilled: Rate Food & Shipper"])
    end

    subgraph SystemLane["OFDH Platform Engine Lane"]
        S_Validate{"Validate Delivery Radius\n(Distance <= 5 km?)"}
        S_Throttling{"Check Hub Capacity\n(Active Load < 90%?)"}
        S_Pricing["Calculate Full Price Breakdown\n(Subtotal + 15k Base + 5k/km - Voucher)"]
        S_CreateOrder["Create Order (Status: PLACED)\nSplit into KDS Station Tickets"]
        S_Dispatch["Proximity Dispatch: Assign Nearest Shipper"]
        S_NotifyCustomer["Send Live Status Notification"]
    end

    subgraph KitchenLane["Hub Kitchen Staff Lane"]
        K_Review["Review Incoming Order on KDS"]
        K_Confirm["Confirm Order (Status: CONFIRMED)"]
        K_Cook["Cook Dishes in Parallel across Stations\n(Broth, Grill, Assembly)"]
        K_Pack["Assemble & Package All Brand Dishes"]
        K_Rack["Place in Staging Rack & Scan Barcode\n(Status: READY_FOR_PICKUP)"]
    end

    subgraph ShipperLane["Shipper Lane"]
        Sh_Accept["Accept Proximity Dispatch Job"]
        Sh_Arrive["Arrive at Hub Staging Rack"]
        Sh_Scan["Scan Order QR Code to Verify Custody\n(Status: PICKED_UP_IN_TRANSIT)"]
        Sh_Transit["Transit to Customer Location"]
        Sh_Dropoff["Drop off Order & Collect COD Cash / Signature\n(Status: DELIVERED)"]
    end

    subgraph AccountingLane["Accounting & Management Lane"]
        A_Ledger["Record Transaction & Surcharge Allocation"]
        A_ShiftRecon["Reconcile Shipper COD Cash Ledger at Shift End"]
        A_Report["Update Operational Analytics\n(Hub Capacity, Transit Times, Brand Sales)"]
    end

    C_Start --> C_Cart
    C_Cart --> C_Checkout
    C_Checkout --> C_Place
    C_Place --> S_Validate
    S_Validate -- "Yes (<= 5km)" --> S_Pricing
    S_Validate -- "No (> 5km)" --> C_Cart
    S_Pricing --> S_Throttling
    S_Throttling -- "Normal (< 90%)" --> S_CreateOrder
    S_Throttling -- "Overloaded (>= 90%)" --> S_Pricing
    S_CreateOrder --> K_Review
    K_Review --> K_Confirm
    K_Confirm --> S_NotifyCustomer
    S_NotifyCustomer --> C_Wait
    K_Confirm --> K_Cook
    K_Cook --> K_Pack
    K_Pack --> K_Rack
    K_Rack --> S_Dispatch
    S_Dispatch --> Sh_Accept
    Sh_Accept --> Sh_Arrive
    Sh_Arrive --> Sh_Scan
    Sh_Scan --> Sh_Transit
    Sh_Transit --> Sh_Dropoff
    Sh_Dropoff --> C_Receive
    C_Receive --> C_End
    Sh_Dropoff --> A_Ledger
    A_Ledger --> A_ShiftRecon
    A_ShiftRecon --> A_Report
```
