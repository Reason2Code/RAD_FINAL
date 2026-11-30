# Use Case #10: System Sequence Diagram (SSD)

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.4)

---

## 1. System Sequence Diagram

```mermaid
sequenceDiagram
    autonumber
    actor Shipper as Delivery Shipper
    participant Sys as :System

    Note over Shipper, Sys: Phase 1: Dispatch Job Acceptance & Hub Pickup
    Shipper->>Sys: acceptDeliveryDispatch(dispatchId, shipperId)
    activate Sys
    Sys-->>Shipper: dispatchDetails: DispatchDTO
    deactivate Sys

    Shipper->>Sys: confirmHubPickup(orderId, scannedQrCode, shipperId)
    activate Sys
    Sys-->>Shipper: pickupStatus: PickupStatusDTO
    deactivate Sys

    Note over Shipper, Sys: Phase 2: Live GPS Transit to Customer
    loop Every 15 seconds during transit
        Shipper->>Sys: updateTransitLocation(orderId, latitude, longitude)
        activate Sys
        Sys-->>Shipper: locUpdated: boolean
        deactivate Sys
    end

    Note over Shipper, Sys: Phase 3: Doorstep Handoff or Exception Handling
    alt Normal Doorstep Delivery (Prepaid or COD)
        Shipper->>Sys: confirmDeliveryDropoff(orderId, paymentMode, cashCollected, signatureData)
        activate Sys
        Sys-->>Shipper: receiptDTO: DeliveryReceiptDTO
        deactivate Sys
    else Exception: Customer Unreachable (3 calls / 10 mins)
        Shipper->>Sys: reportDeliveryFailure(orderId, reasonCode, proofPhotoUri)
        activate Sys
        Sys-->>Shipper: failureReport: FailureReportDTO
        deactivate Sys
    end
```

---

## 2. Input/Output Message Dictionary

| Message Signature | Description | Return Value / DTO |
| :--- | :--- | :--- |
| `acceptDeliveryDispatch(dispatchId: string, shipperId: string)` | Shipper taps accept on incoming dispatch push offer. | `dispatchDetails`: Contains pickup hub address, rack slot code, customer drop-off coordinates, and estimated fee payout. |
| `confirmHubPickup(orderId: string, scannedQrCode: string, shipperId: string)` | Shipper scans thermal bag QR code in staging rack. | `pickupStatus`: Returns `success = true`, sets order state to `PICKED_UP_IN_TRANSIT`, and frees physical rack slot. |
| `updateTransitLocation(orderId: string, latitude: double, longitude: double)` | Mobile app broadcasts GPS coordinates. | `locUpdated`: Confirms coordinates received; updates customer tracking map. |
| `confirmDeliveryDropoff(orderId: string, paymentMode: string, cashCollected: decimal, signatureData: string)` | Driver records completed delivery, collected cash, and customer signature. | `receiptDTO`: Returns order status `DELIVERED`, logs cash to driver ledger, and generates customer digital invoice. |
| `reportDeliveryFailure(orderId: string, reasonCode: string, proofPhotoUri: string)` | Driver reports unable to complete drop-off after 10-minute wait and 3 calls. | `failureReport`: Sets status to `FAILED_DELIVERY` and routes return navigation to hub. |
