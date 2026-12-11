"""
Design Token System - Single Source of Truth for All Visual Design Decisions
============================================================================

This module contains the Theme class which centralizes all design tokens extracted
from the updated Figma designs (figma/assets/common.css and 18 screen HTML files).

All components should import tokens from this module rather than hardcoding values.
"""


class Theme:
    """
    Centralized design token system matching Figma common.css specifications.

    Color tokens extracted from figma/assets/common.css:
    - Page background: #f4f5f7
    - Surface: #ffffff
    - Subtle: #f8f9fb
    - Muted: #eef0f4
    - Brand primary: #b84405
    - Brand primary hover: #993703
    - Brand soft: #fff2eb
    - Brand border: #f7cbb2
    - Text primary: #161a22
    - Text secondary: #4b5565
    - Text muted: #7a8494
    - Border light: #e2e6ee
    - Border medium: #cfd6e2
    - Success: #e6f6ee / #0f7a46 / #a7dfc2
    - Info: #e6f1fb / #0c589c / #c5def7
    - Warning: #fff6e5 / #9c5a00 / #fde68a
    - Danger: #fdecec / #b91c1c / #f8c2c2
    """

    # =========================================================================
    # COLOR TOKENS - Direct from Figma common.css
    # =========================================================================

    # Backgrounds
    BACKGROUND = '#f4f5f7'
    SURFACE = '#ffffff'
    SUBTLE_BG = '#f8f9fb'
    BG_SUBTLE = SUBTLE_BG  # alias used in reporting_dashboard_view.py
    MUTED_BG = '#eef0f4'

    # Brand (Primary)
    PRIMARY = '#b84405'
    PRIMARY_HOVER = '#993703'
    PRIMARY_SOFT = '#fff2eb'
    PRIMARY_BORDER = '#f7cbb2'

    # Text
    TEXT_PRIMARY = '#161a22'
    TEXT_SECONDARY = '#4b5565'
    TEXT_MUTED = '#7a8494'

    # Borders
    BORDER_LIGHT = '#e2e6ee'
    BORDER_MEDIUM = '#cfd6e2'

    # Semantic Colors
    SUCCESS_BG = '#e6f6ee'
    SUCCESS_TEXT = '#0f7a46'
    SUCCESS_BORDER = '#a7dfc2'
    SUCCESS = '#137a48'  # For progress bars, icons

    INFO_BG = '#e6f1fb'
    INFO_TEXT = '#0c589c'
    INFO_BORDER = '#c5def7'
    INFO = '#0c589c'

    WARNING_BG = '#fff6e5'
    WARNING_TEXT = '#9c5a00'
    WARNING_BORDER = '#fde68a'
    WARNING = '#d97706'

    DANGER_BG = '#fdecec'
    DANGER_TEXT = '#b91c1c'
    DANGER_BORDER = '#f8c2c2'
    DANGER = '#b91c1c'

    # Legacy aliases for ERROR_* naming (used in reporting_dashboard_view.py and financial_dashboard_view.py)
    ERROR_BG = DANGER_BG
    ERROR_TEXT = DANGER_TEXT
    ERROR_BORDER = DANGER_BORDER
    ERROR = DANGER

    # =========================================================================
    # LEGACY ALIASES (from deleted ui_components.py Theme)
    # Kept so existing views still import cleanly.
    # =========================================================================

    # Layout / container
    CONTAINER = 'w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8'
    PAGE_CONTAINER = 'w-full min-h-screen bg-[#f4f5f7]'
    FLEX_WRAP = 'flex flex-wrap'
    HEADER_HEIGHT = 'h-16'           # 64px
    HEADER_HEIGHT_MOBILE = 'h-14'    # 56px

    # Grid
    GRID_COLS_1 = 'grid-cols-1'
    GRID_COLS_2 = 'sm:grid-cols-2'
    GRID_COLS_3 = 'lg:grid-cols-3'
    GRID_COLS_4 = 'xl:grid-cols-4'
    GRID_GAP = 'gap-4'

    # Backgrounds / borders (legacy names)
    INPUT_BG = '#f8f9fb'            # alias of SUBTLE_BG
    BG_SECONDARY_LIGHT = '#f8f9fb'
    BG_TERTIARY_LIGHT = '#f8f9fb'
    BG_QUATERNARY_LIGHT = '#f8f9fb'
    BORDER = '#e2e6ee'              # alias of BORDER_LIGHT
    DIVIDER_LIGHT = '#e2e6ee'       # alias of BORDER_LIGHT
    OVERLAY_SCRIM_DARK = '#0f172a'  # dark scrim for modals

    # Semantic legacy names
    PRIMARY_BG = '#fff2eb'          # alias of PRIMARY_SOFT
    PRIMARY_LIGHT = '#fff2eb'       # alias of PRIMARY_SOFT
    PRIMARY_LIGHT_BG = '#fff2eb'    # alias of PRIMARY_SOFT
    PRIMARY_BORDER_LIGHT = '#f7cbb2'  # alias of PRIMARY_BORDER
    SECONDARY = '#0c589c'           # alias of INFO_TEXT (blue brand color)
    SECONDARY_BG = '#e6f1fb'        # alias of INFO_BG
    TEXT_DARK = '#161a22'           # alias of TEXT_PRIMARY
    ERROR_BG = '#fdecec'            # alias of DANGER_BG
    SUCCESS_DARK = '#137a48'        # alias of SUCCESS
    SUCCESS_DARKER = '#0f7a46'      # alias of SUCCESS_TEXT
    SUCCESS_LIGHT = '#e6f6ee'       # alias of SUCCESS_BG
    ERROR_DARK = '#b91c1c'          # alias of DANGER

    # =========================================================================
    # GRADIENTS
    # =========================================================================

    GRADIENT_PRIMARY = 'linear-gradient(135deg, #b84405 0%, #993703 100%)'
    GRADIENT_TOP_ACCENT = 'linear-gradient(90deg, #b84405 0%, #0c589c 100%)'
    GRADIENT_HERO = 'linear-gradient(120deg, #1e2430 0%, #3b2618 55%, #6b3410 100%)'

    # =========================================================================
    # TYPOGRAPHY
    # =========================================================================

    FONT_SANS = '"Inter", "Noto Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif'
    FONT_MONO = '"JetBrains Mono", "Fira Code", "SF Mono", Menlo, monospace'

    # Text size classes (matching Figma specs)
    TEXT_DISPLAY = 'text-4xl sm:text-5xl'
    TEXT_H1 = 'text-3xl sm:text-4xl'
    TEXT_H2 = 'text-2xl sm:text-3xl'
    TEXT_H3 = 'text-xl sm:text-2xl'
    TEXT_H4 = 'text-lg sm:text-xl'
    TEXT_H5 = 'text-base sm:text-lg'
    TEXT_BODY = 'text-base'
    TEXT_BODY_SM = 'text-sm'
    TEXT_SM = 'text-sm'
    TEXT_CAPTION = 'text-xs'
    TEXT_MONO = 'font-mono'

    # =========================================================================
    # LEGACY / COMPATIBILITY ALIASES (older views reference these names)
    # =========================================================================

    TEXT_3XL = 'text-3xl'
    TEXT_H6 = 'text-sm sm:text-base'
    TEXT_DARK = TEXT_PRIMARY
    SECONDARY = TEXT_SECONDARY
    BORDER = BORDER_LIGHT
    DIVIDER_LIGHT = 'border-[#e2e6ee]'
    CONTAINER = 'w-full max-w-[1240px] mx-auto px-4 sm:px-6'
    PAGE_CONTAINER = CONTAINER
    FLEX_WRAP = 'flex flex-wrap'
    GRID_GAP = 'gap-3 sm:gap-4'
    GRID_COLS_1 = 'grid-cols-1'
    GRID_COLS_2 = 'grid-cols-1 sm:grid-cols-2'
    GRID_COLS_3 = 'grid-cols-1 sm:grid-cols-3'
    GRID_COLS_4 = 'grid-cols-2 sm:grid-cols-4'
    HEADER_HEIGHT = 'h-14'
    HEADER_HEIGHT_MOBILE = 'h-16'
    INPUT_BG = 'bg-white'
    OVERLAY_SCRIM_DARK = 'bg-[rgba(15,23,42,0.55)]'
    CARD_GRADIENT_TOP = 'border-t-4 border-[#b84405]'
    # Background scale
    BG_SECONDARY_LIGHT = SUBTLE_BG
    BG_TERTIARY_LIGHT = MUTED_BG
    BG_QUATERNARY_LIGHT = BACKGROUND
    PRIMARY_BG = PRIMARY_SOFT
    PRIMARY_LIGHT = PRIMARY
    PRIMARY_LIGHT_BG = PRIMARY_SOFT
    PRIMARY_BORDER_LIGHT = PRIMARY_BORDER
    SUCCESS_LIGHT = SUCCESS_BG
    SUCCESS_DARK = SUCCESS
    SUCCESS_DARKER = '#0a5c34'
    ERROR = DANGER
    ERROR_DARK = '#7f1d1d'
    ERROR_BG = DANGER_BG
    ERROR_BORDER = DANGER_BORDER
    # Status badges
    BADGE_SUCCESS = f'bg-[{SUCCESS_BG}] text-[{SUCCESS_TEXT}] border border-[{SUCCESS_BORDER}] rounded-full'
    BADGE_WARNING = f'bg-[{WARNING_BG}] text-[{WARNING_TEXT}] border border-[{WARNING_BORDER}] rounded-full'
    BADGE_DANGER = f'bg-[{DANGER_BG}] text-[{DANGER_TEXT}] border border-[{DANGER_BORDER}] rounded-full'
    BADGE_SECONDARY = f'bg-[{MUTED_BG}] text-[{TEXT_SECONDARY}] border border-[{BORDER_MEDIUM}] rounded-full'

    # =========================================================================
    # SPACING & LAYOUT
    # =========================================================================

    # Border radius
    RADIUS_SM = '6px'
    RADIUS_MD = '10px'
    RADIUS_LG = '14px'
    RADIUS_XL = '18px'
    RADIUS_FULL = '999px'

    # Shadows
    SHADOW_CARD = '0 2px 10px rgba(15, 23, 42, 0.05)'
    SHADOW_MODAL = '0 18px 44px rgba(15, 23, 42, 0.24)'
    SHADOW_ELEVATED = '0 8px 24px rgba(15, 23, 42, 0.12)'

    # Breakpoints (mobile-first)
    BP_SM = '640px'
    BP_MD = '768px'
    BP_LG = '900px'
    BP_XL = '1024px'
    BP_2XL = '1280px'

    # Container max-widths (from Figma)
    MAX_WIDTH_REGISTRATION = '440px'
    MAX_WIDTH_OTP = '420px'
    MAX_WIDTH_MODAL_DEFAULT = '520px'
    MAX_WIDTH_MODAL_SMALL = '480px'
    MAX_WIDTH_MOBILE_SHELL = '430px'
    MAX_WIDTH_ADDRESS = '820px'
    MAX_WIDTH_CHECKOUT = '1160px'
    MAX_WIDTH_PAYMENT = '1140px'
    MAX_WIDTH_DASHBOARD = '1240px'

    # Touch targets (mobile-first)
    TOUCH_TARGET_SM = '40px'
    TOUCH_TARGET_MD = '44px'
    TOUCH_TARGET_LG = '48px'
    TOUCH_TARGET_XL = '56px'

    # =========================================================================
    # COMPONENT BASE CLASSES
    # =========================================================================

    CARD_BASE = 'bg-white rounded-xl border border-[#e2e6ee] shadow-sm'
    CARD_ELEVATED = 'bg-white rounded-xl border border-[#e2e6ee] shadow-[0_8px_24px_rgba(15,23,42,0.12)]'
    CARD_INTERACTIVE = 'bg-white rounded-xl border border-[#e2e6ee] shadow-sm hover:shadow-[0_8px_24px_rgba(15,23,42,0.12)] transition-shadow duration-200'
    CARD_PADDING = 'p-5 sm:p-6'

    # Modal / dialog base
    MODAL_BASE = 'bg-white rounded-xl border border-[#e2e6ee] shadow-[0_18px_44px_rgba(15,23,42,0.24)] overflow-hidden'

    # Input focus ring (composable with INPUT_BASE / custom inputs)
    INPUT_FOCUS = 'focus:border-[#b84405] focus:ring-2 focus:ring-[#fff2eb] focus:outline-none transition-all'

    # Button base (composable with size/variant classes)
    BUTTON_BASE = 'inline-flex items-center justify-center gap-2 font-semibold rounded-lg transition-colors disabled:opacity-60 disabled:cursor-not-allowed'

    # Button variants
    BTN_PRIMARY = 'bg-[#b84405] text-white font-semibold rounded-lg px-6 py-3 hover:bg-[#993703] transition-colors'
    BTN_PRIMARY_SM = 'bg-[#b84405] text-white font-semibold rounded-lg px-4 py-2 hover:bg-[#993703] transition-colors'
    BTN_SECONDARY = 'bg-[#0c589c] text-white font-semibold rounded-lg px-6 py-3 hover:bg-[#0a4a85] transition-colors'
    BTN_OUTLINE = 'bg-white text-[#161a22] font-semibold rounded-lg px-6 py-3 border border-[#cfd6e2] hover:bg-[#f8f9fb] transition-colors'
    BTN_GHOST = 'bg-transparent text-[#4b5565] font-semibold rounded-lg px-6 py-3 hover:bg-[#f4f5f7] transition-colors'
    BTN_DANGER = 'bg-[#b91c1c] text-white font-semibold rounded-lg px-6 py-3 hover:bg-[#991b1b] transition-colors'
    BTN_DANGER_OUTLINE = 'bg-white text-[#b91c1c] font-semibold rounded-lg px-6 py-3 border border-[#f8c2c2] hover:bg-[#fdecec] transition-colors'

    # Input variants
    INPUT_BASE = 'w-full bg-[#f8f9fb] border border-[#cfd6e2] rounded-lg px-4 py-3 text-[#161a22] placeholder:text-[#7a8494] focus:border-[#b84405] focus:ring-2 focus:ring-[#fff2eb] focus:outline-none transition-all'
    INPUT_SM = 'w-full bg-[#f8f9fb] border border-[#cfd6e2] rounded-lg px-3 py-2 text-sm text-[#161a22] placeholder:text-[#7a8494] focus:border-[#b84405] focus:ring-2 focus:ring-[#fff2eb] focus:outline-none transition-all'

    # Badge variants
    BADGE_SUCCESS = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#e6f6ee] text-[#0f7a46] border border-[#a7dfc2]'
    BADGE_INFO = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#e6f1fb] text-[#0c589c] border border-[#c5def7]'
    BADGE_WARNING = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#fff6e5] text-[#9c5a00] border border-[#fde68a]'
    BADGE_DANGER = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#fdecec] text-[#b91c1c] border border-[#f8c2c2]'
    BADGE_NEUTRAL = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#eef0f4] text-[#4b5565] border border-[#e2e6ee]'

    # Status chip variants (for order/item status)
    STATUS_PENDING = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#fff2eb] text-[#b84405] border border-[#f7cbb2]'
    STATUS_IN_PROGRESS = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#e6f1fb] text-[#0c589c] border border-[#c5def7]'
    STATUS_COOKED = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#e6f6ee] text-[#0f7a46] border border-[#a7dfc2]'
    STATUS_STAGED = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#f8f9fb] text-[#0f7a46] border border-[#a7dfc2]'
    STATUS_READY = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-bold bg-[#137a48] text-white'

    # Station accent colors (6px top bar)
    STATION_BROTH_ACCENT = 'border-t-6 border-[#b84405]'
    STATION_GRILL_ACCENT = 'border-t-6 border-[#b91c1c]'
    STATION_ASSEMBLY_ACCENT = 'border-t-6 border-[#137a48]'

    # =========================================================================
    # HELPER METHODS
    # =========================================================================

    @classmethod
    def get_button_classes(cls, variant: str = 'primary', size: str = 'md') -> str:
        """Get button classes for variant and size."""
        variants = {
            'primary': cls.BTN_PRIMARY,
            'secondary': cls.BTN_SECONDARY,
            'outline': cls.BTN_OUTLINE,
            'ghost': cls.BTN_GHOST,
            'danger': cls.BTN_DANGER,
            'danger_outline': cls.BTN_DANGER_OUTLINE,
        }
        sizes = {
            'sm': 'px-3 py-1.5 text-sm',
            'md': 'px-6 py-3 text-base',
            'lg': 'px-8 py-4 text-lg',
        }
        base = variants.get(variant, cls.BTN_PRIMARY)
        size_cls = sizes.get(size, sizes['md'])
        return f'{base} {size_cls}'

    @classmethod
    def get_input_classes(cls, size: str = 'md') -> str:
        """Get input classes for size."""
        sizes = {
            'sm': cls.INPUT_SM,
            'md': cls.INPUT_BASE,
            'lg': cls.INPUT_BASE + ' text-lg py-4',
        }
        return sizes.get(size, cls.INPUT_BASE)

    @classmethod
    def get_badge_classes(cls, variant: str = 'neutral') -> str:
        """Get badge classes for variant."""
        variants = {
            'success': cls.BADGE_SUCCESS,
            'info': cls.BADGE_INFO,
            'warning': cls.BADGE_WARNING,
            'danger': cls.BADGE_DANGER,
            'neutral': cls.BADGE_NEUTRAL,
        }
        return variants.get(variant, cls.BADGE_NEUTRAL)

    @classmethod
    def get_status_chip_classes(cls, status: str) -> str:
        """Get status chip classes for status."""
        variants = {
            'PENDING': cls.STATUS_PENDING,
            'IN_PROGRESS': cls.STATUS_IN_PROGRESS,
            'IN_PREPARATION': cls.STATUS_IN_PROGRESS,
            'COOKED': cls.STATUS_COOKED,
            'STAGED': cls.STATUS_STAGED,
            'READY': cls.STATUS_READY,
        }
        return variants.get(status.upper(), cls.STATUS_PENDING)

    @classmethod
    def get_station_accent(cls, station: str) -> str:
        """Get station accent class."""
        variants = {
            'BROTH': cls.STATION_BROTH_ACCENT,
            'GRILL': cls.STATION_GRILL_ACCENT,
            'ASSEMBLY': cls.STATION_ASSEMBLY_ACCENT,
        }
        return variants.get(station.upper(), cls.STATION_BROTH_ACCENT)

    @classmethod
    def get_card_classes(cls, variant: str = 'default') -> str:
        """Get card classes for a given variant."""
        variant_map = {
            'default': cls.CARD_BASE,
            'elevated': cls.CARD_ELEVATED,
            'interactive': cls.CARD_INTERACTIVE,
        }
        return variant_map.get(variant, variant_map['default'])