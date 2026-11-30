# Use Case #8: Activity Diagram

**Author**: Member 2 (Huỳnh Trần Thiên Phú — `524H0023` — *Fulfillment Operations Lead & Sprint Master*)  
**Report Section**: Section II (2.2.3)

---

## 1. Kitchen KDS Fulfillment Activity Diagram

```mermaid
flowchart TD
    StartNode(["● Order Confirmed by Platform Engine"]) --> SplitTickets["System splits Order into Station Prep Tickets\n(Broth, Grill, Assembly)"]

    subgraph KDSEngine["Kitchen Display System (KDS) Subsystem"]
        SplitTickets --> QueueDisplay["Route and prioritize tickets on station touch monitors"]
        StartPrepRec["Set PrepTicket Status = IN_PREPARATION\nSet Order Status = PREPARING"]
        MarkCookedRec["Set PrepTicket Status = COOKED\nRecord Item Completion Time"]
        CheckAllCooked{"Are ALL Station\nTickets Cooked?"}
        UpdateReadyState["Set Order Status = READY_FOR_PICKUP\nAssign Staging Rack Code\nNotify Proximity Dispatch Engine"]
    end

    subgraph StationCooks["Station Cooks Lane (Broth / Grill / Fryer)"]
        QueueDisplay --> ViewQueue["Cook views station queue"]
        ViewQueue --> ClaimTicket["Cook selects ticket and taps 'Start Prep'"]
        ClaimTicket --> StartPrepRec
        StartPrepRec --> CookDish["Cook prepares dish following brand recipe"]
        
        CookDish --> StockoutCheck{"Ingredient Depleted?"}
        StockoutCheck -- "Yes" --> Trigger86["Tap 'Report Stockout'\nSystem deactivates item in catalog"]
        Trigger86 --> EndStockout(["Manager Alerted / Order Paused"])
        StockoutCheck -- "No" --> FinishCook["Finish cooking and place on central counter"]
        FinishCook --> MarkCookedRec
    end

    MarkCookedRec --> CheckAllCooked
    CheckAllCooked -- "No (Other stations still cooking)" --> WaitForOthers["Wait for parallel station tickets"]
    WaitForOthers --> CheckAllCooked

    subgraph AssemblyStaff["Assembly & Staging Staff Lane"]
        CheckAllCooked -- "Yes (100% Items Cooked)" --> SoundChime["Assembly monitor chimes\nDisplay consolidated packing checklist"]
        SoundChime --> InspectItems{"Quality & Packaging\nInspection Passed?"}
        InspectItems -- "No (Spilled/Cold)" --> Remake["Tap 'Remake Item'\nGenerate urgent rush ticket"]
        Remake --> QueueDisplay
        InspectItems -- "Yes" --> PackBag["Consolidate multi-brand dishes into insulated thermal bag"]
        PackBag --> SealSticker["Seal with tamper-evident barcode sticker"]
        SealSticker --> ScanRack["Scan bag barcode and assign Staging Rack slot\n(e.g., RACK-A03)"]
        ScanRack --> UpdateReadyState
    end

    UpdateReadyState --> EndNode(["◉ Order Ready for Shipper Pickup (Handoff to UC #10)"])
```

---

## 2. Activity Workflow Narrative
1. **Station Ticket Splitting (Fork)**: Upon order confirmation, the KDS engine parses the `OrderItem` list and splits it into discrete `PrepTicket` records based on the dish type (e.g. Pho goes to Broth Station, grilled pork goes to Grill Station).
2. **Parallel Cooking**: Cooks at different physical stations work concurrently, independent of each other.
3. **Assembly Synchronization (Join)**: The central packing terminal waits until **every** station ticket associated with the parent `orderId` transitions to `COOKED`.
4. **Thermal Sealing & Staging**: Assembly staff verifies items against the digital checklist, seals the bag with a tamper-evident sticker, and registers the bag into a physical rack slot (`RACK-A03`), which instantly makes the order available for shipper pickup.
