# Use Case #10: State Machine Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.4)

---

## 1. Delivery Assignment Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> BROADCASTED : orderReadyForPickup() / filterNearbyShippers()

    state "BROADCASTED (30s Timer)" as BROADCASTED
    state "ACCEPTED (En Route to Hub)" as ACCEPTED
    state "ARRIVED_AT_HUB (At Staging Bay)" as ARRIVED_AT_HUB
    state "IN_TRANSIT (Heading to Customer)" as IN_TRANSIT
    state "ARRIVED_AT_DESTINATION (At Doorstep)" as ARRIVED_AT_DESTINATION
    state "DELIVERED (Drop-off Complete)" as DELIVERED
    state "COD_RECONCILED (Shift Balance Settled)" as COD_RECONCILED
    state "FAILED_DELIVERY (Customer Unreachable)" as FAILED_DELIVERY
    state "RETURNED_TO_HUB (Restocked / Disposed)" as RETURNED_TO_HUB

    BROADCASTED --> ACCEPTED : acceptDeliveryDispatch() [within 30s]
    BROADCASTED --> [*] : timeout(30s) / cascadeToNextDriver()

    ACCEPTED --> ARRIVED_AT_HUB : enterHubGeofence()
    ARRIVED_AT_HUB --> IN_TRANSIT : confirmHubPickup() [qrMatchesOrder == true] / freeRackSlot()

    IN_TRANSIT --> ARRIVED_AT_DESTINATION : tapArrivedAtDestination() / notifyCustomerArrival()

    ARRIVED_AT_DESTINATION --> DELIVERED : confirmDeliveryDropoff() [signatureRecorded == true] / creditCashLedger()
    ARRIVED_AT_DESTINATION --> FAILED_DELIVERY : reportDeliveryFailure() [calls >= 3 && wait >= 10m]

    FAILED_DELIVERY --> RETURNED_TO_HUB : handoffToHubManager()
    RETURNED_TO_HUB --> [*]

    DELIVERED --> COD_RECONCILED : reconcileShiftLedger() [cashOnHand == recordedCOD]
    COD_RECONCILED --> [*]
```

---

## 2. State Transition Table

| Current State | Triggering Event | Guard Condition | Target State | Action / Output |
| :--- | :--- | :--- | :--- | :--- |
| `BROADCASTED` | `acceptDeliveryDispatch()` | Timer $\le$ 30s; Cash balance $\le$ 500k VND | `ACCEPTED` | Lock assignment; generate turn-by-turn route to hub. |
| `BROADCASTED` | `timeout()` | Timer $>$ 30s without response | `[*]` | Reassign job to the next nearest active shipper. |
| `ACCEPTED` | `enterHubGeofence()` | GPS distance to hub $\le$ 50m | `ARRIVED_AT_HUB` | Enable barcode camera scanner on mobile view. |
| `ARRIVED_AT_HUB`| `confirmHubPickup()` | Scanned QR hash == `order.bagHash` | `IN_TRANSIT` | Free staging rack slot; initiate customer live tracking. |
| `IN_TRANSIT` | `tapArrivedAtDestination()`| GPS distance to customer $\le$ 100m | `ARRIVED_AT_DESTINATION`| Send SMS delivery PIN and sound customer arrival notification. |
| `ARRIVED_AT_DESTINATION`| `confirmDeliveryDropoff()`| Digital signature captured; COD cash verified | `DELIVERED` | Update order state; credit shipper daily ledger; trigger rating prompt. |
| `ARRIVED_AT_DESTINATION`| `reportDeliveryFailure()` | Unanswered calls $\ge 3$; wait time $\ge 10\text{ mins}$ | `FAILED_DELIVERY` | Record entrance photo; reverse transit; route return to hub. |
| `DELIVERED` | `reconcileShiftLedger()` | Physical cash collected == Expected COD balance | `COD_RECONCILED` | Close daily shift; release driver payout to bank/e-wallet. |
