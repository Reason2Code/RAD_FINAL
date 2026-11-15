# Use Case #10: Activity Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.4)

---

## 1. Shipper Dispatch & Delivery Activity Diagram

```mermaid
flowchart TD
    StartNode(["● Order READY_FOR_PICKUP in Staging Rack"]) --> DispatchProximity["Dispatch Engine filters idle shippers within 3km"]

    subgraph DispatchEngine["Central Dispatch Engine Lane"]
        DispatchProximity --> BroadcastJob["Send push dispatch offer with 30s acceptance timer"]
        WaitAccept{"Shipper Accepts\nwithin 30s?"}
        BroadcastJob --> WaitAccept
        WaitAccept -- "No (Timeout/Reject)" --> Reassign["Cascade to next nearest shipper"]
        Reassign --> BroadcastJob
        WaitAccept -- "Yes" --> LockJob["Assign driver to DeliveryAssignment\nState: ACCEPTED"]
        VerifyQR{"Does scanned QR\nmatch orderId?"}
        UpdateTransit["Set Order Status = PICKED_UP_IN_TRANSIT\nRelease Rack Slot\nEnable Live GPS Streaming"]
        VerifyQR -- "Yes" --> UpdateTransit
    end

    subgraph ShipperLane["Shipper Mobile App Lane"]
        LockJob --> NavigateHub["Driver follows GPS navigation to Hub pickup bay"]
        NavigateHub --> LocateRack["Locate assigned staging rack slot (e.g. RACK-A03)"]
        LocateRack --> ScanBagQR["Scan QR barcode on thermal bag"]
        ScanBagQR --> VerifyQR
        VerifyQR -- "No (Mismatch)" --> ErrorAlert["Sound warning buzzer:\n'Wrong Package Scanned'"]
        ErrorAlert --> LocateRack

        UpdateTransit --> DriveCustomer["Drive towards customer delivery address"]
        DriveCustomer --> TapArrived["Tap 'Arrived at Destination'\nSystem alerts customer"]
    end

    subgraph DropoffLane["Customer Drop-off & Reconciliation Lane"]
        TapArrived --> ContactCustomer{"Customer present\nat door / lobby?"}
        
        ContactCustomer -- "No (Unreachable)" --> WaitTenMins["Call customer 3 times over 10 minutes"]
        WaitTenMins --> StillNoAnswer{"Answered?"}
        StillNoAnswer -- "No" --> ReportFailure["Tap 'Report Customer Unreachable'\nUpload entrance photo proof"]
        ReportFailure --> ReturnHub["Return meal package to Hub Manager\nStatus: FAILED_DELIVERY"]
        ReturnHub --> EndFailed(["Order Aborted / Refund Base Charge"])

        ContactCustomer -- "Yes" --> CheckPayMode{"Order Payment Mode?"}
        StillNoAnswer -- "Yes" --> CheckPayMode

        CheckPayMode -- "Prepaid (Gateway/Card)" --> CollectSign["Display contactless delivery confirmation"]
        CheckPayMode -- "Cash on Delivery (COD)" --> CollectCash["Collect cash from customer\nCheck amount <= 500,000 VND"]
        CollectCash --> CollectSign

        CollectSign --> CustomerSignature["Customer signs on mobile screen or inputs OTP"]
        CustomerSignature --> FinalizeDelivery["Tap 'Confirm Delivery'\nStatus: DELIVERED\nCredit cash to Shipper Daily Ledger"]
    end

    FinalizeDelivery --> EndDelivered(["◉ Delivery Complete: Prompt Ratings & Payout"])
```

---

## 2. Activity Workflow Narrative
1. **Automated Proximity Dispatch**: When UC #8 marks an order ready, the dispatch engine broadcasts a 30-second offer to the closest idle driver whose unremitted cash balance is under 500,000 VND.
2. **Barcode Custody Handshake**: Custody transfer is cryptographically verified when the shipper scans the tamper-evident QR code affixed to the thermal bag in the staging rack. A mismatched scan is rejected with an audible warning.
3. **Live In-Transit Tracking**: Once verified, the order status switches to `PICKED_UP_IN_TRANSIT` and the rack slot is freed for incoming orders.
4. **Doorstep Handoff & Cash Integrity**: The driver verifies customer identity, collects COD cash if applicable, collects a digital signature, and completes the delivery, updating both order status and the driver's daily cash ledger.
