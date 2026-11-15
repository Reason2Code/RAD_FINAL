# Section 2.1.7: Domain Model Class Diagram (DMD)

**Author**: Member 3 (Phạm Nguyễn Khánh Đăng — `524H0006`) & Member 2 (`524H0023`)

---

## 1. Conceptual Domain Model Class Diagram

```mermaid
classDiagram
    direction TB
    class Customer {
        +string customerId
        +string email
        +string fullName
        +DateTime createdAt
    }
    class LocalCustomer {
        +string vietnamesePhone
        +boolean otpVerified
    }
    class TouristCustomer {
        +string passportNumber
        +string hotelAddress
        +string preferredLanguage
    }
    Customer <|-- LocalCustomer
    Customer <|-- TouristCustomer

    class Address {
        +string addressId
        +string streetAddress
        +string district
        +double latitude
        +double longitude
        +boolean isDefault
    }
    Customer "1" *-- "1..*" Address : maintains

    class Hub {
        +string hubId
        +string hubName
        +string address
        +double maxRadiusKm
        +int currentActiveOrders
        +int maxCapacityOrders
        +boolean isBusy
    }

    class VirtualBrand {
        +string brandId
        +string brandName
        +string cuisineType
        +boolean isActive
    }
    Hub "1" *-- "1..*" VirtualBrand : hosts

    class MenuItem {
        +string itemId
        +string brandId
        +string itemName
        +decimal basePrice
        +boolean isAvailable
    }
    VirtualBrand "1" *-- "1..*" MenuItem : offers

    class Order {
        +string orderId
        +string customerId
        +string hubId
        +DateTime orderTime
        +string orderStatus
        +decimal foodSubtotal
        +decimal deliveryFee
        +decimal discountAmount
        +decimal finalTotal
        +string paymentMode
    }
    Customer "1" --> "0..*" Order : places
    Hub "1" --> "0..*" Order : fulfills

    class OrderItem {
        +string orderItemId
        +string orderId
        +string itemId
        +int quantity
        +decimal unitPrice
        +decimal lineTotal
    }
    Order "1" *-- "1..*" OrderItem : contains
    MenuItem "1" <-- OrderItem : references

    class PrepTicket {
        +string ticketId
        +string orderId
        +string stationType
        +string ticketStatus
        +DateTime startTime
        +DateTime readyTime
    }
    Order "1" *-- "1..*" PrepTicket : split into

    class Shipper {
        +string shipperId
        +string fullName
        +string phone
        +string vehiclePlate
        +decimal dailyCashBalance
        +string currentStatus
    }

    class DeliveryAssignment {
        +string assignmentId
        +string orderId
        +string shipperId
        +DateTime dispatchTime
        +DateTime pickupTime
        +DateTime deliveredTime
        +string deliveryStatus
        +decimal codCashCollected
    }
    Order "1" -- "0..1" DeliveryAssignment : assigned via
    Shipper "1" -- "0..*" DeliveryAssignment : undertakes

    class Voucher {
        +string voucherCode
        +double discountPercent
        +decimal maxDiscountAmount
        +DateTime expiryDate
        +boolean isActive
    }
    Order "0..*" --> "0..1" Voucher : applies
```

---

## 2. Core Architectural Features
* **Generalization**: `Customer` specializes into `LocalCustomer` (Vietnamese phone regex + OTP) and `TouristCustomer` (Passport + Hotel address).
* **Composition**: `Customer *-- Address`, `Hub *-- VirtualBrand *-- MenuItem`, `Order *-- OrderItem`, and `Order *-- PrepTicket`.
* **Association Class**: `DeliveryAssignment` models the dynamic coupling between `Order` and `Shipper` with transit timestamps and COD collected cash.
