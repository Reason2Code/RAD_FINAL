"""Repository bundle aggregator for the vertical slice (author: 524H0003)."""
from __future__ import annotations

from dataclasses import dataclass

from .customer_repository import InMemoryCustomerRepository
from .hub_repository import InMemoryHubRepository
from .menu_repository import InMemoryMenuRepository
from .order_repository import InMemoryOrderRepository
from .voucher_repository import InMemoryVoucherRepository
from .virtual_brand_repository import InMemoryVirtualBrandRepository
from .menu_item_repository import InMemoryMenuItemRepository


@dataclass
class RepositoryBundle:
    customers: InMemoryCustomerRepository
    hubs: InMemoryHubRepository
    menu_items: InMemoryMenuRepository
    orders: InMemoryOrderRepository
    vouchers: InMemoryVoucherRepository
    brands: InMemoryVirtualBrandRepository
    items: InMemoryMenuItemRepository
