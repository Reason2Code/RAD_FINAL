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
| Presentation | `presentation/registration_view.py` | `RegistrationView` |
| Presentation | `presentation/checkout_view.py` | `CheckoutView` |
| Controller | `controllers/customer_controller.py` | `CustomerAccountController` |
| Controller | `controllers/order_controller.py` | `OrderPlacementController` |
| Domain service | `domain/services/customer_service.py` | `CustomerService` |
| Domain service | `domain/services/order_service.py` | `OrderPlacementService` |
| Entity base | `domain/entities/customer_account.py` | `CustomerAccount(ABC)` |
| Entity subclass | `domain/entities/local_customer.py` | `LocalCustomer` |
| Aggregate | `domain/entities/order_aggregate.py` | `Order` |
| Repository | `data_access/repositories/customer_repository.py` | `InMemoryCustomerRepository` |
| Repository bundle | `data_access/repositories/repository_bundle.py` | `RepositoryBundle` |
| DTO | `controllers/address_dto.py` | `AddressDTO` |
| Enum | `domain/entities/order_enums.py` | `OrderState`, `PaymentMethod`, `PaymentState` |

### 1.3. Ngoại lệ hiện hữu — không mở rộng thêm

- `domain/entities/money.py`: hàm `money()` và các hằng số ở module level.
- `presentation/demo.py`: `main()`, `seed_data()` và ba adapter class trong cùng một file.

Khi chạm vào các file này, hãy tách tiếp theo nguyên tắc 1.1.

---

## 2. Ràng buộc 2 — Giao diện bằng NiceGUI

- Mọi view mới trong `presentation/` phải là **class**, giữ nguyên hợp đồng với Controller như `RegistrationView` / `CheckoutView`, nhưng dùng NiceGUI thay vì CLI.
- Dùng `from nicegui import ui` và các thành phần `ui.*` (`ui.label`, `ui.input`, `ui.button`, `ui.table`, `ui.dialog`, ...). **Không dùng `print()` / `input()` cho UI.**
- Không dùng template Django/Jinja, không dùng file HTML tĩnh. Các thư mục `presentation/templates/` và `presentation/static/` hiện chỉ chứa `.gitkeep` — giữ làm placeholder, không dùng làm UI.
- Không đưa logic nghiệp vụ vào view. View chỉ gọi Controller → Domain Service → Repository.

### 2.1. Cài đặt & chạy

```bash
.venv/bin/pip install nicegui
.venv/bin/python -m src.presentation.demo   # demo CLI hiện tại (legacy)
```

> [!NOTE]
> `registration_view.py` và `checkout_view.py` hiện là CLI prototype, được giữ lại để chạy demo và test. Khi migrate sang NiceGUI, giữ nguyên tên class và cách Controller gọi vào.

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
