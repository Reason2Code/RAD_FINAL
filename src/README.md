# `src/` — Quy ước bắt buộc: OOP + NiceGUI (không dùng Django)

> [!IMPORTANT]
> Áp dụng cho **mọi code mới và mọi code được chỉnh sửa** trong `src/`. Ba ràng buộc dưới đây là bắt buộc, không phải khuyến nghị. Code không đúng chuẩn sẽ bị từ chối khi review.

| # | Ràng buộc | Yêu cầu cụ thể | Cách kiểm tra |
| --- | --- | --- | --- |
| 1 | **OOP** | Mọi logic nằm trong class; một class chính mỗi file | `grep -rn "^class " src/` |
| 2 | **NiceGUI** | Giao diện là class Python dùng API `ui.*`; không `print()` / `input()` | Review `src/presentation/` |
| 3 | **Không Django** | Cấm import `django`, `manage.py`, `settings.py`, ORM/migration | `grep -rni "django" src/ --include="*.py"` |

Tác giả: **Nguyễn Việt Anh — 524H0003** · Customer Experience Lead · UC #1 Register Customer, UC #3 Place an Order.

---

## 1. Ràng buộc 1 — Viết theo OOP

### 1.1. Nguyên tắc

- Mọi logic nghiệp vụ nằm trong **class**; không viết hàm rời ở module level.
- Một file `.py` chứa **một class chính**. Tên file là `snake_case` của class (ngoại lệ: `order_aggregate.py` chứa `Order`, `money.py` chứa hằng số + hàm tiện ích).
- Dùng `@dataclass` cho DTO, entity và value object; dùng `ABC` + subclass cho họ đối tượng; gom enum liên quan vào file `*enums.py`.
- **Inject dependency qua `__init__`** (constructor). Không tự tạo repository/service bên trong class khác.
- Không dùng biến global có trạng thái. Hằng số dùng chung gom trong module riêng (`money.py`).

### 1.2. Pattern hiện có trong repo

| Layer | File | Class |
| --- | --- | --- |
| Presentation | `presentation/pages/registration_page.py` | `RegistrationPage` |
| Presentation | `presentation/pages/checkout_page.py` | `CheckoutPage` |
| Presentation | `presentation/pages/kitchen_page.py` | `KitchenPage` |
| Presentation | `presentation/pages/shipper_page.py` | `ShipperPage` |
| Presentation | `presentation/pages/catalog_page.py` | `CatalogPage` |
| Presentation | `presentation/pages/brand_detail_page.py` | `BrandDetailPage` |
| Presentation | `presentation/pages/reporting_page.py` | `ReportingPage` |
| Presentation | `presentation/pages/home_page.py` | `HomePage` |
| Presentation | `presentation/pages/login_page.py` | `LoginPage` |
| Presentation | `presentation/pages/access_denied_page.py` | `AccessDeniedPage` |
| Presentation | `presentation/components/layout.py` | `Layout` |
| Presentation | `presentation/components/ui_components.py` | `Theme`, `Card`, `Form`, `FormField`, `Alert`, `DecorativeBackdrop` |
| Presentation | `presentation/bootstrap.py` | `DemoMaps`, `DemoPaymentGateway`, `DemoOTP`, `seed_data` |
| Controller | `controllers/customer_controller.py` | `CustomerAccountController` |
| Controller | `controllers/order_controller.py` | `OrderPlacementController` |
| Controller | `controllers/kitchen_controller.py` | `KitchenOrderController` |
| Controller | `controllers/delivery_controller.py` | `ShipperDeliveryController` |
| Controller | `controllers/menu_catalog_controller.py` | `MenuCatalogController` |
| Controller | `controllers/management_report_controller.py` | `ManagementReportController` |
| Domain service | `domain/services/customer_service.py` | `CustomerService` |
| Domain service | `domain/services/order_service.py` | `OrderPlacementService` |
| Domain service | `domain/services/kitchen_service.py` | `KitchenFulfillmentService` |
| Domain service | `domain/services/cash_ledger_service.py` | `CashLedgerService` |
| Domain service | `domain/services/delivery_service.py` | `DeliveryDispatchService` |
| Domain service | `domain/services/catalog_service.py` | `CatalogService` |
| Domain service | `domain/services/report_analytics_service.py` | `ReportAnalyticsService` |
| Entity base | `domain/entities/customer_account.py` | `CustomerAccount(ABC)` |
| Entity subclass | `domain/entities/local_customer.py` | `LocalCustomer` |
| Aggregate | `domain/entities/order_aggregate.py` | `Order` |
| Repository | `data_access/repositories/customer_repository.py` | `InMemoryCustomerRepository` |
| Repository bundle | `data_access/repositories/repository_bundle.py` | `RepositoryBundle` |
| DTO | `controllers/address_dto.py` | `AddressDTO` |
| Enum | `domain/entities/order_enums.py` | `OrderState`, `PaymentMethod`, `PaymentState` |

### 1.3. Ngoại lệ hiện hữu — không mở rộng thêm

- `domain/entities/money.py`: hàm `money()` và các hằng số ở module level.

Khi chạm vào các file này, hãy tách tiếp theo nguyên tắc 1.1.

---

## 2. Ràng buộc 2 — Giao diện bằng NiceGUI

- Mọi view mới trong `presentation/` phải là **class**, giữ nguyên hợp đồng với Controller như `RegistrationPage` / `CheckoutPage`, nhưng dùng NiceGUI thay vì CLI.
- Dùng `from nicegui import ui` và các thành phần `ui.*` (`ui.label`, `ui.input`, `ui.button`, `ui.table`, `ui.dialog`, ...). **Không dùng `print()` / `input()` cho UI.**
- Không dùng template Django/Jinja, không dùng file HTML tĩnh. Các thư mục `presentation/templates/` và `presentation/static/` hiện chỉ chứa `.gitkeep` — giữ làm placeholder, không dùng làm UI.
- Không đưa logic nghiệp vụ vào view. View chỉ gọi Controller → Domain Service → Repository.

### 2.1. Cài đặt & chạy

```bash
.venv/bin/pip install nicegui
.venv/bin/python -m src.presentation.app   # Unified 6-UC NiceGUI app on port 8093
```

> [!NOTE]
> Legacy CLI prototype views (`registration_view.py`, `checkout_view.py`, `address_management_view.py`) have been retired. The unified app uses NiceGUI pages in `presentation/pages/`.

### 2.2. Skeleton view NiceGUI (tham khảo — chưa thêm vào code)

```python
from nicegui import ui

from ..controllers.customer_controller import CustomerAccountController


class RegistrationPage:
    def __init__(self, controller: CustomerAccountController):
        self.controller = controller

    def build(self) -> None:
        with ui.card():
            name = ui.input("Full name")
            phone = ui.input("Phone")
            password = ui.input("Password", password=True)
            ui.button(
                "Register",
                on_click=lambda: self._submit(name.value, phone.value, password.value),
            )

    def _submit(self, name: str, phone: str, password: str) -> None:
        try:
            customer = self.controller.register_local(name, phone, password)
            ui.notify(f"OTP sent to {customer.contact_identifier()}")
        except ValueError as exc:
            ui.notify(str(exc), type="negative")
```

---

## 3. Unified Application Architecture

### 3.1. Single Entry Point

All 6 Use Cases are consolidated into **one unified NiceGUI application** at `src/presentation/app.py`:

| UC | Route | Page Class |
| --- | --- | --- |
| UC1 Register Customer | `/register` | `RegistrationPage` |
| UC3 Place Order | `/checkout` | `CheckoutPage` |
| UC8 Prepare Order (KDS) | `/kitchen` | `KitchenPage` |
| UC10 Deliver Order COD | `/shipper` | `ShipperPage` |
| UC14 Manage Brands Catalog | `/catalog` | `CatalogPage` |
| UC16 Produce Management Reports | `/reports` | `ReportingPage` |

### 3.2. Shared Infrastructure

- **Bootstrap Module** (`presentation/bootstrap.py`): Shared demo adapters (`DemoMaps`, `DemoPaymentGateway`, `DemoOTP`) and unified `seed_data()` function.
- **Theme Design Tokens** (`presentation/components/ui_components.py`): Centralized `Theme` class with all color, spacing, typography, and radius constants. All views use `Theme.*` constants instead of hardcoded hex colors.
- **Decorative Backdrop** (`presentation/components/ui_components.py`): Reusable `DecorativeBackdrop.create()` for consistent page backgrounds.
- **Layout Component** (`presentation/components/layout.py`): Shared `Layout` with RBAC-aware navigation drawer and top bar.
- **RBAC System**: `AccessControlPolicy`, `RoleAuthManager`, `SessionManager` with per-client token storage via `app.storage.user`.

### 3.3. Legacy Shim Entry Points

The following files are thin shims that delegate to the unified app:

- `presentation/nicegui_app.py`
- `presentation/fulfillment_app.py`
- `presentation/platform_management_app.py`
- `presentation/demo.py`

All run on port **8093** with the same `storage_secret`.

---

## 3. Ràng buộc 3 — Không còn Django

- Cấm import `django`; cấm tạo `manage.py`, `settings.py`, `urls.py` hoặc app Django.
- Cấm dùng Django ORM / migration thay cho `data_access/repositories/`.
- Cấm dùng template engine của Django (`{{ }}`, `{% %}`) trong UI — dùng NiceGUI.
- Repo hiện tại **không có** Django (không có dependency manifest, không có file cấu hình), nên không cần xóa gì. Chỉ cần không thêm vào.

---

## 4. Luồng phụ thuộc (bắt buộc)

```mermaid
flowchart LR
    V["Presentation / NiceGUI View"] --> C["Controller / DTO"]
    C --> D["Domain Service / Entity"]
    D --> R["Data Access / Repository"]
```

> [!WARNING]
> View **không được** gọi thẳng Domain hoặc Repository. Mọi thao tác phải đi qua Controller. Theo `README.md` gốc: *Direct calls from View to Domain or Repository will be penalised.*

---

## 5. Cấu trúc thư mục

```text
src/
├── controllers/            # Controller + DTO (AddressDTO, CartItemDTO, CheckoutDTO)
├── data_access/
│   └── repositories/       # InMemory*Repository, RepositoryBundle
├── domain/
│   ├── entities/           # Entity, value object, enum
│   └── services/           # Service, result object
└── presentation/           # View (NiceGUI), demo, templates/, static/
```

Không dùng `__init__.py` — repo dùng namespace package của Python 3. Chạy mọi lệnh từ thư mục gốc `/workspaces/RAD_FINAL`.

---

## 6. Checklist trước khi commit

- [ ] Mọi class mới nằm trong file riêng, tên file khớp class.
- [ ] Không có hàm/logic nghiệp vụ rời ở module level.
- [ ] View là class, dùng `ui.*`, không `print()` / `input()`.
- [ ] View chỉ gọi Controller; không gọi Domain/Repository trực tiếp.
- [ ] `grep -rni "django" src/ --include="*.py"` không trả kết quả.
- [ ] Chạy `.venv/bin/python -m pytest tests/ -q` — 44 test pass.
- [ ] Commit message có `(524H0003)`.
