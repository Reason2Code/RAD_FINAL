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

    CARD_BASE = 'bg-white rounded-[14px] shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
    CARD_PADDING = 'p-4 sm:p-5'

    MODAL_BASE = 'w-full max-w-[520px] bg-white rounded-[14px] shadow-[0_18px_44px_rgba(15,23,42,0.24)] overflow-hidden'

    INPUT_BASE = 'w-full bg-white border border-[#cfd6e2] rounded-[6px] outline-none transition-all duration-200'
    INPUT_FOCUS = 'focus:ring-2 focus:ring-[#b84405] focus:border-transparent'

    BUTTON_BASE = 'inline-flex items-center justify-center font-semibold rounded-[10px] transition-all duration-200'

    # =========================================================================
    # HELPER METHODS
    # =========================================================================

    @classmethod
    def get_input_classes(cls, size: str = 'md') -> str:
        """Get input classes for a given size."""
        size_map = {
            'sm': 'px-3 py-2 text-sm',
            'md': 'px-4 py-2.5 text-sm',
            'lg': 'px-4 py-3 text-base',
        }
        base = f'{cls.INPUT_BASE} {cls.INPUT_FOCUS}'
        return f'{base} {size_map.get(size, size_map["md"])}'

    @classmethod
    def get_button_classes(cls, variant: str = 'primary', size: str = 'md', full_width: bool = False) -> str:
        """Get button classes for a given variant and size."""
        variant_map = {
            'primary': f'bg-[{cls.PRIMARY}] text-white hover:bg-[{cls.PRIMARY_HOVER}]',
            'secondary': f'bg-[{cls.SUBTLE_BG}] text-[{cls.TEXT_SECONDARY}] hover:bg-[{cls.MUTED_BG}] border border-[{cls.BORDER_MEDIUM}]',
            'outline': f'bg-transparent text-[{cls.PRIMARY}] border border-[{cls.PRIMARY}] hover:bg-[{cls.PRIMARY_SOFT}]',
            'ghost': f'bg-transparent text-[{cls.TEXT_SECONDARY}] hover:bg-[{cls.MUTED_BG}]',
            'success': f'bg-[{cls.SUCCESS}] text-white hover:bg-[{cls.SUCCESS_TEXT}]',
            'danger': f'bg-[{cls.DANGER}] text-white hover:bg-[{cls.DANGER_TEXT}]',
            'info': f'bg-[{cls.INFO}] text-white hover:bg-[{cls.INFO_TEXT}]',
        }

        size_map = {
            'sm': 'px-3 py-1.5 text-xs',
            'md': 'px-4 py-2 text-sm',
            'lg': 'px-5 py-2.5 text-base',
        }

        width = 'w-full' if full_width else ''

        return f'{cls.BUTTON_BASE} {variant_map.get(variant, variant_map["primary"])} {size_map.get(size, size_map["md"])} {width}'

    @classmethod
    def get_card_classes(cls, variant: str = 'default') -> str:
        """Get card classes for a given variant."""
        variant_map = {
            'default': cls.CARD_BASE,
            'elevated': f'{cls.CARD_BASE} shadow-[{cls.SHADOW_ELEVATED}]',
            'modal': cls.MODAL_BASE,
        }
        return variant_map.get(variant, variant_map['default'])