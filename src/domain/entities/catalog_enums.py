"""Catalog enumerations for UC #14 (author: 524H0006)."""
from enum import Enum

class MenuItemState(str, Enum):
    AVAILABLE = "AVAILABLE"
    OUT_OF_STOCK = "OUT_OF_STOCK"
    ARCHIVED = "ARCHIVED"

class StationType(str, Enum):
    GRILL = "GRILL"
    BROTH = "BROTH"
    ASSEMBLY = "ASSEMBLY"

class DiscountType(str, Enum):
    PERCENTAGE = "PERCENTAGE"
    FIXED = "FIXEd"