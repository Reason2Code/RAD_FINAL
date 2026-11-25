"""Repository bundle aggregator for the vertical slice (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass, field

from .customer_repository import InMemoryCustomerRepository
from .delivery_repository import InMemoryDeliveryRepository
from .hub_repository import InMemoryHubRepository
from .kitchen_repository import InMemoryKitchenRepository
from .menu_repository import InMemoryMenuRepository
from .order_repository import InMemoryOrderRepository
from .voucher_repository import InMemoryVoucherRepository


@dataclass
class RepositoryBundle:
    customers: InMemoryCustomerRepository
    hubs: InMemoryHubRepository
    menu_items: InMemoryMenuRepository
    orders: InMemoryOrderRepository
    vouchers: InMemoryVoucherRepository
    kitchen: InMemoryKitchenRepository = field(default_factory=InMemoryKitchenRepository)
    deliveries: InMemoryDeliveryRepository = field(default_factory=InMemoryDeliveryRepository)
