"""
UI Components Package
=====================

Modular component library for NiceGUI application.
All components use Theme design tokens from figma/common.css.

Structure:
- theme.py: Theme class with all design tokens
- base_components.py: Reusable base components (Card, Form, Alert, etc.)
- uc14_components.py: UC14-specific components (MetricCard, FilterBar, etc.)
- screens/: Screen-level components for each use case
"""

# Theme - single source of truth for all design tokens
from .theme import Theme

# Base components
from .base_components import (
    Card,
    FormField,
    Form,
    Stepper,
    DataTable,
    Alert,
    LoadingSpinner,
    ConfirmDialog,
    DecorativeBackdrop,
)

# UC14-specific components
from .uc14_components import (
    MetricCard,
    FilterBar,
    StatusBadge,
    ModalBase,
    KPICard,
    DataTableColumns,
    ResponsiveDataTable,
)

# Screen components
from .screens.customer_registration import CustomerRegistrationScreen
from .screens.verify_otp import VerifyOTPScreen
from .screens.add_virtual_brand_modal import AddVirtualBrandModal
from .screens.add_menu_item_modal import AddMenuItemModal
from .screens.delivery_addresses import DeliveryAddressesScreen
from .screens.order_pricing_summary import OrderPricingSummaryScreen
from .screens.select_delivery_address import SelectDeliveryAddressScreen
from .screens.select_payment_method import SelectPaymentMethodScreen
from .screens.shipper_confirm_pickup import ShipperConfirmPickupScreen
from .screens.shipper_in_transit import ShipperInTransitScreen
from .screens.shipper_shift_cash_ledger import ShipperShiftCashLedgerScreen
from .screens.financial_reports_blank import FinancialReportsBlankScreen

__all__ = [
    # Theme
    'Theme',
    # Base components
    'Card',
    'FormField',
    'Form',
    'Stepper',
    'DataTable',
    'Alert',
    'LoadingSpinner',
    'ConfirmDialog',
    'DecorativeBackdrop',
    # UC14 components
    'MetricCard',
    'FilterBar',
    'StatusBadge',
    'ModalBase',
    'KPICard',
    'DataTableColumns',
    'ResponsiveDataTable',
    # Screen components
    'CustomerRegistrationScreen',
    'VerifyOTPScreen',
    'AddVirtualBrandModal',
    'AddMenuItemModal',
    'DeliveryAddressesScreen',
    'OrderPricingSummaryScreen',
    'SelectDeliveryAddressScreen',
    'SelectPaymentMethodScreen',
    'ShipperConfirmPickupScreen',
    'ShipperInTransitScreen',
    'ShipperShiftCashLedgerScreen',
    'FinancialReportsBlankScreen',
]