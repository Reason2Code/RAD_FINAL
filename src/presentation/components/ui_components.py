"""Reusable UI components for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Callable, Optional, Any
from dataclasses import dataclass, field


class _ThemeMeta(type):
    def __getattr__(cls, name):
        from .theme import Theme as _CanonicalTheme
        return getattr(_CanonicalTheme, name)


class Theme(metaclass=_ThemeMeta):
    """Centralized design tokens for SaigonBite - Mobile First approach.

    Delegates any missing attribute to the canonical token set in
    ``src.presentation.components.theme`` so both class definitions stay in sync.
    """


    # Colors - Updated to match Figma common.css
    PRIMARY = '#b84405'           # Brand primary (deep orange)
    PRIMARY_HOVER = '#993703'     # Brand primary hover
    PRIMARY_SOFT = '#fff2eb'      # Brand soft background
    PRIMARY_BORDER = '#f7cbb2'    # Brand border
    SECONDARY = '#006398'         # Blue (info)
    SECONDARY_BG = '#e6f1fb'      # Light blue background
    SECONDARY_TEXT = '#0c589c'    # Blue text
    BACKGROUND = '#f4f5f7'        # Page background
    SURFACE = '#ffffff'           # Card/surface background
    SUBTLE_BG = '#f8f9fb'         # Subtle background (was INPUT_BG)
    MUTED_BG = '#eef0f4'          # Muted background
    BORDER_LIGHT = '#e2e6ee'      # Light border
    BORDER_MEDIUM = '#cfd6e2'     # Medium border
    TEXT_PRIMARY = '#161a22'      # Primary text
    TEXT_SECONDARY = '#4b5565'    # Secondary text
    TEXT_MUTED = '#7a8494'        # Muted text
    TEXT_DARK = '#263143'         # Dark secondary text (kitchen/delivery)
    ERROR = '#b91c1c'             # Error red (danger)
    ERROR_BG = '#fdecec'          # Light error background
    ERROR_BORDER = '#f8c2c2'      # Light error border
    SUCCESS = '#137a48'           # Success green (darker)
    SUCCESS_BG = '#e6f6ee'        # Light success background
    SUCCESS_BORDER = '#a7dfc2'    # Light success border
    SUCCESS_TEXT = '#0f7a46'      # Success text color
    WARNING = '#d97706'           # Warning amber
    WARNING_BG = '#fff6e5'        # Light warning background
    WARNING_TEXT = '#9c5a00'      # Warning text color
    INFO = '#0c589c'              # Info blue
    INFO_BG = '#e6f1fb'           # Light info background
    INFO_TEXT = '#0c589c'         # Info text color

    # Gradients - Updated to match Figma
    GRADIENT_PRIMARY = 'linear-gradient(90deg, #b84405, #006398)'
    GRADIENT_PRIMARY_REVERSE = 'linear-gradient(90deg, #006398, #b84405)'
    GRADIENT_TOP_ACCENT = 'linear-gradient(90deg, #b84405 0%, #b84405 65%, #0c589c 65%, #0c589c 100%)'

    # Shadows - Updated to match Figma
    SHADOW_SM = '0 1px 2px 0 rgb(0 0 0 / 0.05)'
    SHADOW_CARD = '0 2px 10px rgba(15, 23, 42, 0.05)'
    SHADOW_MD = '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)'
    SHADOW_LG = '0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)'
    SHADOW_MODAL = '0 18px 44px rgba(15, 23, 42, 0.24)'
    SHADOW_XL = '0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)'

    # Border Radius - Updated to match Figma
    RADIUS_SM = '6px'
    RADIUS_MD = '10px'
    RADIUS_LG = '14px'
    RADIUS_XL = '16px'
    RADIUS_PILL = '999px'

    # Spacing (Tailwind scale)
    SPACE_1 = '0.25rem'   # 4px
    SPACE_2 = '0.5rem'    # 8px
    SPACE_3 = '0.75rem'   # 12px
    SPACE_4 = '1rem'      # 16px
    SPACE_5 = '1.25rem'   # 20px
    SPACE_6 = '1.5rem'    # 24px
    SPACE_8 = '2rem'      # 32px
    SPACE_10 = '2.5rem'   # 40px
    SPACE_12 = '3rem'     # 48px

    # Typography
    FONT_SANS = "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
    FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"
    TEXT_XS = '0.75rem'     # 12px
    TEXT_SM = '0.875rem'    # 14px
    TEXT_BASE = '1rem'      # 16px
    TEXT_LG = '1.125rem'    # 18px
    TEXT_XL = '1.25rem'     # 20px
    TEXT_2XL = '1.5rem'     # 24px
    TEXT_3XL = '1.875rem'   # 30px
    TEXT_4XL = '2.25rem'    # 36px

    # Font Weights
    FONT_NORMAL = '400'
    FONT_MEDIUM = '500'
    FONT_SEMIBOLD = '600'
    FONT_BOLD = '700'
    FONT_EXTRABOLD = '800'

    # Touch Targets (Mobile First)
    TOUCH_TARGET_SM = '40px'   # Minimum 40px
    TOUCH_TARGET_MD = '44px'   # iOS standard
    TOUCH_TARGET_LG = '48px'   # Material Design standard
    TOUCH_TARGET_XL = '56px'   # Large touch target

    # Breakpoints (Mobile First)
    BP_SM = '640px'   # Small tablets
    BP_MD = '768px'   # Tablets
    BP_LG = '1024px'  # Laptops
    BP_XL = '1280px'  # Desktops
    BP_2XL = '1536px' # Large desktops

    # Z-Index
    Z_DROPDOWN = '100'
    Z_STICKY = '200'
    Z_MODAL = '300'
    Z_POPOVER = '400'
    Z_TOAST = '500'
    Z_TOOLTIP = '600'

    # Transitions
    TRANSITION_FAST = '150ms ease'
    TRANSITION_NORMAL = '200ms ease'
    TRANSITION_SLOW = '300ms ease'

    # Component-specific classes (Tailwind)
    # Container
    CONTAINER = 'w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8'
    CONTAINER_FLUID = 'w-full px-4 sm:px-6 lg:px-8'

    # Card
    CARD_BASE = 'bg-white rounded-[14px] shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
    CARD_PADDING = 'p-4 sm:p-6'
    CARD_GRADIENT_TOP = 'relative overflow-hidden'

    # Input - Updated to match Figma (bg-subtle, border-light, radius-sm)
    INPUT_BASE = 'w-full bg-[#f8f9fb] border border-[#e2e6ee] rounded-[6px] px-4 transition-colors duration-200'
    INPUT_FOCUS = 'focus:outline-none focus:ring-2 focus:ring-[#b84405] focus:border-transparent'
    INPUT_ERROR = 'border-[#b91c1c] focus:ring-[#b91c1c]'
    INPUT_HEIGHT_SM = 'h-10'    # 40px
    INPUT_HEIGHT_MD = 'h-12'    # 48px - Mobile standard
    INPUT_HEIGHT_LG = 'h-14'    # 56px

    # Button - Updated to match Figma
    BTN_BASE = 'font-semibold rounded-[10px] transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2'
    BTN_PRIMARY = 'bg-[#b84405] text-white hover:bg-[#993703] focus:ring-[#b84405]'
    BTN_SECONDARY = 'bg-[#006398] text-white hover:bg-[#005280] focus:ring-[#006398]'
    BTN_OUTLINE = 'bg-transparent border-2 border-[#b84405] text-[#b84405] hover:bg-[#b84405] hover:text-white focus:ring-[#b84405]'
    BTN_GHOST = 'bg-transparent text-[#b84405] hover:bg-[#fff2eb] focus:ring-[#b84405]'
    BTN_DANGER = 'bg-[#b91c1c] text-white hover:bg-[#991b1b] focus:ring-[#b91c1c]'
    BTN_HEIGHT_SM = 'h-10 px-3 text-sm'    # 40px
    BTN_HEIGHT_MD = 'h-12 px-4 text-base'   # 48px - Mobile standard
    BTN_HEIGHT_LG = 'h-14 px-6 text-lg'     # 56px
    BTN_FULL_WIDTH = 'w-full'

    # Badge - Updated to match Figma
    BADGE_BASE = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold'
    BADGE_PRIMARY = 'bg-[#fff2eb] text-[#b84405]'
    BADGE_SECONDARY = 'bg-[#e6f1fb] text-[#0c589c]'
    BADGE_SUCCESS = 'bg-[#e6f6ee] text-[#0f7a46]'
    BADGE_WARNING = 'bg-[#fff6e5] text-[#9c5a00]'
    BADGE_DANGER = 'bg-[#fdecec] text-[#b91c1c]'

    # Layout
    HEADER_HEIGHT = 'h-16'           # 64px
    HEADER_HEIGHT_MOBILE = 'h-14'    # 56px
    FOOTER_HEIGHT = 'h-12'           # 48px

    # Grid
    GRID_COLS_1 = 'grid-cols-1'
    GRID_COLS_2 = 'sm:grid-cols-2'
    GRID_COLS_3 = 'lg:grid-cols-3'
    GRID_COLS_4 = 'xl:grid-cols-4'
    GRID_GAP = 'gap-4'
    GRID_GAP_SM = 'gap-3'
    GRID_GAP_LG = 'gap-6'

    # Flex
    FLEX_CENTER = 'flex items-center justify-center'
    FLEX_BETWEEN = 'flex items-center justify-between'
    FLEX_START = 'flex items-center justify-start'
    FLEX_COL = 'flex flex-col'
    FLEX_COL_CENTER = 'flex flex-col items-center justify-center'
    FLEX_COL_START = 'flex flex-col items-start'
    FLEX_WRAP = 'flex flex-wrap'
    FLEX_1 = 'flex-1'

    # Text
    TEXT_H1 = 'text-3xl sm:text-4xl font-extrabold tracking-tight'
    TEXT_H2 = 'text-2xl sm:text-3xl font-bold tracking-tight'
    TEXT_H3 = 'text-xl sm:text-2xl font-semibold'
    TEXT_H4 = 'text-lg sm:text-xl font-semibold'
    TEXT_H5 = 'text-base sm:text-lg font-medium'
    TEXT_H6 = 'text-sm sm:text-base font-medium'
    TEXT_BODY = 'text-base sm:text-lg'
    TEXT_BODY_SM = 'text-sm'
    TEXT_CAPTION = 'text-xs text-[#7a8494]'

    # Page
    PAGE_CONTAINER = 'w-full min-h-screen bg-[#f4f5f7]'
    PAGE_CONTENT = 'w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12'
    PAGE_CARD_MAX_WIDTH = 'max-w-[440px]'  # Updated to match registration card max-width
    
    @classmethod
    def get_input_classes(cls, size: str = 'md', error: bool = False) -> str:
        """Get input classes based on size and error state."""
        height_map = {
            'sm': cls.INPUT_HEIGHT_SM,
            'md': cls.INPUT_HEIGHT_MD,
            'lg': cls.INPUT_HEIGHT_LG,
        }
        classes = f'{cls.INPUT_BASE} {height_map.get(size, cls.INPUT_HEIGHT_MD)} {cls.INPUT_FOCUS}'
        if error:
            classes += f' {cls.INPUT_ERROR}'
        return classes
    
    @classmethod
    def get_button_classes(cls, variant: str = 'primary', size: str = 'md', full_width: bool = False) -> str:
        """Get button classes based on variant and size."""
        variant_map = {
            'primary': cls.BTN_PRIMARY,
            'secondary': cls.BTN_SECONDARY,
            'outline': cls.BTN_OUTLINE,
            'ghost': cls.BTN_GHOST,
            'danger': cls.BTN_DANGER,
        }
        size_map = {
            'sm': cls.BTN_HEIGHT_SM,
            'md': cls.BTN_HEIGHT_MD,
            'lg': cls.BTN_HEIGHT_LG,
        }
        classes = f'{cls.BTN_BASE} {variant_map.get(variant, cls.BTN_PRIMARY)} {size_map.get(size, cls.BTN_HEIGHT_MD)}'
        if full_width:
            classes += f' {cls.BTN_FULL_WIDTH}'
        return classes
    
    @classmethod
    def get_card_classes(cls, padded: bool = True, gradient_top: bool = True) -> str:
        """Get card classes."""
        classes = cls.CARD_BASE
        if padded:
            classes += f' {cls.CARD_PADDING}'
        if gradient_top:
            classes += f' {cls.CARD_GRADIENT_TOP}'
        return classes


class DecorativeBackdrop:
    """Reusable decorative background blur elements for registration pages."""

    @staticmethod
    def create() -> ui.element:
        """Create decorative background circles for registration pages."""
        return ui.html(f'''
            <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 0; overflow: hidden;">
                <div style="position: absolute; top: -100px; left: 50%; transform: translateX(-50%); width: 384px; height: 384px; border-radius: 50%; background: rgba(184, 68, 5, 0.1); filter: blur(64px);"></div>
                <div style="position: absolute; bottom: -100px; right: 50%; transform: translateX(50%); width: 288px; height: 288px; border-radius: 50%; background: rgba(0, 99, 152, 0.1); filter: blur(64px);"></div>
            </div>
        ''')


@dataclass
class FormField:
    """Configuration for a form field."""
    name: str
    label: str
    field_type: str = 'text'  # text, password, email, number, select, textarea
    required: bool = False
    placeholder: str = ''
    options: dict = None
    value: Any = None  # Initial value for select, etc.
    validation: Callable[[str], bool] = None
    error_message: str = ''
    size: str = 'md'  # sm, md, lg


class Card:
    """Styled card component using Theme design tokens."""

    def __init__(
        self, 
        title: str = '', 
        subtitle: str = '', 
        padded: bool = True,
        gradient_top: bool = True,
        classes: str = 'w-full',
        variant: str = 'default'  # default, outlined, elevated
    ):
        self.title = title
        self.subtitle = subtitle
        self.padded = padded
        self.gradient_top = gradient_top
        self.classes = classes
        self.variant = variant
        self._card: Optional[ui.element] = None
        self._content_container: Optional[ui.element] = None

    def __enter__(self):
        # Build card classes using Theme
        card_classes = [Theme.CARD_BASE, self.classes]
        
        if self.padded:
            card_classes.append(Theme.CARD_PADDING)
        if self.gradient_top:
            card_classes.append(Theme.CARD_GRADIENT_TOP)
            
        # Variant-specific styles
        if self.variant == 'outlined':
            card_classes.append('border-2')
            card_classes.append(f'border-[{Theme.BORDER}]')
        elif self.variant == 'elevated':
            card_classes.append('shadow-xl')
        
        self._card = ui.card().classes(' '.join(card_classes))
        
        # Add clean top accent border without border-image (preserves rounded corners)
        if self.gradient_top:
            self._card.style(f'border-top: 3px solid {Theme.PRIMARY};')
            
        self._card.__enter__()
        
        if self.title:
            with ui.row().classes('w-full items-center justify-between mb-4'):
                ui.label(self.title).classes(Theme.TEXT_H6)
                if self.subtitle:
                    ui.label(self.subtitle).classes(f'{Theme.TEXT_BODY_SM} text-gray-500')
                    
        self._content_container = ui.column().classes('w-full gap-4')
        self._content_container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._content_container:
            self._content_container.__exit__(exc_type, exc_val, exc_tb)
        if self._card:
            self._card.__exit__(exc_type, exc_val, exc_tb)

    @property
    def content(self) -> ui.element:
        return self._content_container


class Form:
    """Form builder with validation using Theme design tokens."""

    def __init__(self, on_submit: Callable = None, classes: str = 'w-full gap-4'):
        self.on_submit = on_submit
        self.classes = classes
        self._fields: dict[str, ui.element] = {}
        self._field_configs: dict[str, FormField] = {}
        self._form_container: Optional[ui.element] = None
        self._submit_btn: Optional[ui.element] = None

    def __enter__(self):
        self._form_container = ui.column().classes(self.classes)
        self._form_container.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._form_container:
            self._form_container.__exit__(exc_type, exc_val, exc_tb)

    def add_field(self, config: FormField) -> ui.element:
        """Add a form field based on configuration using Theme."""
        # Get input classes from Theme based on size
        input_classes = Theme.get_input_classes(config.size)

        if config.field_type == 'text':
            field = ui.input(config.label, placeholder=config.placeholder).classes(input_classes)
        elif config.field_type == 'password':
            field = ui.input(config.label, placeholder=config.placeholder, password=True).classes(input_classes)
        elif config.field_type == 'email':
            field = ui.input(config.label, placeholder=config.placeholder).classes(input_classes)
            field.props('type=email')
        elif config.field_type == 'number':
            field = ui.number(config.label, placeholder=config.placeholder).classes(input_classes)
        elif config.field_type == 'select':
            field = ui.select(config.options or {}, label=config.label, value=config.value).classes(input_classes)
        elif config.field_type == 'textarea':
            field = ui.textarea(config.label, placeholder=config.placeholder).classes(input_classes)
        else:
            field = ui.input(config.label, placeholder=config.placeholder).classes(input_classes)

        if config.required:
            field.props('required outlined')
            field.classes('required')

        self._fields[config.name] = field
        self._field_configs[config.name] = config
        return field

    def get_value(self, name: str) -> Any:
        """Get field value."""
        field = self._fields.get(name)
        return field.value if field else None

    def get_all_values(self) -> dict:
        """Get all field values."""
        return {name: field.value for name, field in self._fields.items()}

    def validate(self) -> tuple[bool, dict[str, str]]:
        """Validate all fields. Returns (is_valid, errors_dict)."""
        errors = {}
        for name, config in self._field_configs.items():
            value = self.get_value(name)
            if config.required and (value is None or str(value).strip() == ''):
                errors[name] = config.error_message or f'{config.label} is required'
            elif config.validation and value is not None:
                if not config.validation(str(value)):
                    errors[name] = config.error_message or f'Invalid {config.label.lower()}'
        return len(errors) == 0, errors

    def show_errors(self, errors: dict[str, str]) -> None:
        """Show validation errors on fields."""
        for name, error in errors.items():
            field = self._fields.get(name)
            if field:
                field.props(f'error-message="{error}"')
                field.classes('border-red-500')

    def clear_errors(self) -> None:
        """Clear all field errors."""
        for field in self._fields.values():
            field.props('error-message=""')
            field.classes(remove='border-red-500')

    def add_submit_button(
        self, 
        label: str = 'Submit', 
        variant: str = 'primary', 
        size: str = 'md', 
        full_width: bool = True,
        classes: str = ''
    ) -> ui.element:
        """Add a submit button using Theme design tokens."""
        def handle_submit():
            self.clear_errors()
            is_valid, errors = self.validate()
            if not is_valid:
                self.show_errors(errors)
                return
            if self.on_submit:
                self.on_submit(self.get_all_values())

        btn_classes = Theme.get_button_classes(variant, size, full_width)
        if classes:
            btn_classes += f' {classes}'
            
        self._submit_btn = ui.button(label, on_click=handle_submit).classes(btn_classes)
        return self._submit_btn

    def set_loading(self, loading: bool) -> None:
        """Set loading state on submit button."""
        if self._submit_btn:
            self._submit_btn.props(f'loading={str(loading).lower()}')


class Stepper:
    """Multi-step wizard component using Theme design tokens."""

    def __init__(self, steps: list[str], classes: str = 'w-full'):
        self.steps = steps
        self.classes = classes
        self._current_step = 0
        self._step_panels: list[ui.element] = []
        self._stepper_element: Optional[ui.element] = None
        self._on_step_change: Optional[Callable[[int], None]] = None
        self._step_circles: list[ui.element] = []
        self._step_labels: list[ui.element] = []

    def __enter__(self):
        with ui.column().classes(self.classes) as container:
            # Step indicator
            with ui.row().classes('w-full justify-center items-center gap-2 sm:gap-4 mb-6 flex-wrap') as indicator:
                for i, step in enumerate(self.steps):
                    with ui.column().classes('items-center') as step_col:
                        circle_cls = (
                            f'bg-[{Theme.PRIMARY}] text-white'
                            if i == self._current_step
                            else 'bg-[#e2e6ee] text-[#4b5565]'
                        )
                        circle = ui.label(str(i + 1)).classes(
                            f'w-8 h-8 rounded-full flex items-center justify-center text-sm font-semibold {circle_cls}'
                        )
                        self._step_circles.append(circle)
                        label_cls = (
                            f'text-[{Theme.PRIMARY}] font-semibold'
                            if i == self._current_step
                            else f'text-[{Theme.TEXT_SECONDARY}]'
                        )
                        label = ui.label(step).classes(f'text-xs text-center mt-1 {label_cls}')
                        self._step_labels.append(label)
                    if i < len(self.steps) - 1:
                        ui.icon('chevron_right').classes(f'text-[{Theme.BORDER_MEDIUM}] self-start mt-2')
            self._step_indicator = indicator

            # Step panels container
            self._panels_container = ui.column().classes('w-full')
            self._panels_container.__enter__()

            for i in range(len(self.steps)):
                panel = ui.column().classes('w-full gap-4')
                panel.visible = (i == self._current_step)
                self._step_panels.append(panel)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if hasattr(self, '_panels_container'):
            self._panels_container.__exit__(exc_type, exc_val, exc_tb)

    def get_panel(self, index: int) -> ui.element:
        """Get a step panel by index."""
        if 0 <= index < len(self._step_panels):
            return self._step_panels[index]
        return None

    def current_panel(self) -> ui.element:
        """Get the current step panel."""
        return self.get_panel(self._current_step)

    def next_step(self) -> bool:
        """Go to next step. Returns True if successful."""
        if self._current_step < len(self.steps) - 1:
            self._step_panels[self._current_step].visible = False
            self._current_step += 1
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def prev_step(self) -> bool:
        """Go to previous step. Returns True if successful."""
        if self._current_step > 0:
            self._step_panels[self._current_step].visible = False
            self._current_step -= 1
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def go_to_step(self, index: int) -> bool:
        """Go to a specific step."""
        if 0 <= index < len(self.steps):
            self._step_panels[self._current_step].visible = False
            self._current_step = index
            self._step_panels[self._current_step].visible = True
            self._update_indicator()
            if self._on_step_change:
                self._on_step_change(self._current_step)
            return True
        return False

    def on_step_change(self, handler: Callable[[int], None]) -> None:
        """Set step change handler."""
        self._on_step_change = handler

    def _update_indicator(self) -> None:
        """Update step indicator visual state using Theme colors."""
        all_circle_tokens = f'bg-[{Theme.PRIMARY}] bg-[{Theme.SUCCESS}] bg-[#e2e6ee] bg-gray-200 text-white text-[#4b5565] text-[#7a8494] text-gray-500'
        all_label_tokens = f'text-[{Theme.PRIMARY}] text-[{Theme.SUCCESS}] text-[{Theme.TEXT_SECONDARY}] text-[{Theme.TEXT_MUTED}] text-gray-600 font-medium font-semibold'
        for i, (circle, label) in enumerate(zip(self._step_circles, self._step_labels)):
            circle.classes(remove=all_circle_tokens)
            label.classes(remove=all_label_tokens)
            if i == self._current_step:
                circle.classes(add=f'bg-[{Theme.PRIMARY}] text-white')
                label.classes(add=f'text-[{Theme.PRIMARY}] font-semibold')
            elif i < self._current_step:
                circle.classes(add=f'bg-[{Theme.SUCCESS}] text-white')
                label.classes(add=f'text-[{Theme.SUCCESS}] font-medium')
            else:
                circle.classes(add='bg-[#e2e6ee] text-[#4b5565]')
                label.classes(add=f'text-[{Theme.TEXT_SECONDARY}]')

    @property
    def current_step_index(self) -> int:
        return self._current_step

    @property
    def is_last_step(self) -> bool:
        return self._current_step == len(self.steps) - 1

    @property
    def is_first_step(self) -> bool:
        return self._current_step == 0


class DataTable:
    """Enhanced data table component using Theme design tokens."""

    def __init__(self, columns: list[dict], rows: list[dict] = None, classes: str = 'w-full'):
        self.columns = columns
        self.rows = rows or []
        self.classes = classes
        self._table: Optional[ui.element] = None

    def build(self) -> ui.element:
        """Build the table with Theme styling."""
        self._table = ui.table(
            columns=self.columns,
            rows=self.rows,
            row_key='id' if any(c['name'] == 'id' for c in self.columns) else None
        ).classes(f'{self.classes} {Theme.CARD_BASE}')
        
        # Apply custom styling to table
        self._table.style(f'''
            --q-table-header-bg: {Theme.SUBTLE_BG};
            --q-table-header-color: {Theme.TEXT_PRIMARY};
            --q-table-row-hover-bg: {Theme.SUBTLE_BG};
        ''')
        return self._table

    def update_rows(self, rows: list[dict]) -> None:
        """Update table rows."""
        self.rows = rows
        if self._table:
            self._table.rows = rows
            self._table.update()

    def add_row(self, row: dict) -> None:
        """Add a row."""
        self.rows.append(row)
        if self._table:
            self._table.rows = self.rows
            self._table.update()

    def remove_row(self, key: Any) -> None:
        """Remove a row by key."""
        self.rows = [r for r in self.rows if r.get('id') != key]
        if self._table:
            self._table.rows = self.rows
            self._table.update()


class Alert:
    """Alert/notification banner component using Theme design tokens."""

    @staticmethod
    def success(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_SUCCESS} border border-transparent rounded-[10px] gap-3') as alert:
            ui.icon('check_circle').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes(f'text-[{Theme.SUCCESS_TEXT}]')
        return alert

    @staticmethod
    def error(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_DANGER} border border-transparent rounded-[10px] gap-3') as alert:
            ui.icon('error').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes(f'text-[{Theme.ERROR}]')
        return alert

    @staticmethod
    def warning(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_WARNING} border border-transparent rounded-[10px] gap-3') as alert:
            ui.icon('warning').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes(f'text-[{Theme.WARNING_TEXT}]')
        return alert

    @staticmethod
    def info(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_SECONDARY} border border-transparent rounded-[10px] gap-3') as alert:
            ui.icon('info').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes(f'text-[{Theme.INFO_TEXT}]')
        return alert


class LoadingSpinner:
    """Loading spinner overlay."""

    def __init__(self, message: str = 'Loading...'):
        self.message = message
        self._overlay: Optional[ui.element] = None

    def show(self, message: str = None) -> None:
        """Show the loading spinner."""
        msg = message or self.message
        self._overlay = ui.dialog()
        with self._overlay, ui.card().classes('items-center gap-4 p-6'):
            ui.spinner(size='lg')
            ui.label(msg).classes('text-gray-600')
        self._overlay.open()

    def hide(self) -> None:
        """Hide the loading spinner."""
        if self._overlay:
            self._overlay.close()
            self._overlay = None


class ConfirmDialog:
    """Confirmation dialog."""

    def __init__(self, title: str, message: str, on_confirm: Callable, on_cancel: Callable = None):
        self.title = title
        self.message = message
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel
        self._dialog: Optional[ui.element] = None

    def show(self) -> None:
        """Show the confirmation dialog."""
        self._dialog = ui.dialog()
        with self._dialog, ui.card().classes('p-6 gap-4 rounded-[14px]'):
            ui.label(self.title).classes(f'{Theme.TEXT_H5} font-semibold text-[{Theme.TEXT_PRIMARY}]')
            ui.label(self.message).classes(f'{Theme.TEXT_BODY} text-[{Theme.TEXT_SECONDARY}]')
            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Cancel', on_click=self._handle_cancel).props('flat').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                ui.button('Confirm', on_click=self._handle_confirm).classes(f'bg-[{Theme.ERROR}] text-white rounded-[10px]')
        self._dialog.open()

    def _handle_confirm(self) -> None:
        if self.on_confirm:
            self.on_confirm()
        if self._dialog:
            self._dialog.close()

    def _handle_cancel(self) -> None:
        if self.on_cancel:
            self.on_cancel()
        if self._dialog:
            self._dialog.close()


# =============================================================================
# NEW COMPONENTS FOR UC14 & UC16 - Based on Figma SVG Design Tokens
# =============================================================================

class MetricCard:
    """
    Metric/KPI card component based on Figma SVG specs.
    
    UC14 (Virtual Brand Management): 122px height, rx=12, colored top borders (3px)
    UC16 (Financial Dashboard): 148px height, rx=12, colored top borders (3px)
    
    Variants:
    - 'uc14': 122px height, for brand management dashboard
    - 'uc16': 148px height, for financial reports dashboard
    - 'default': 120px height, generic use
    """

    VARIANT_SPECS = {
        'uc14': {'height': '122px', 'radius': '14px', 'top_border': '3px'},
        'uc16': {'height': '148px', 'radius': '14px', 'top_border': '3px'},
        'default': {'height': '120px', 'radius': '14px', 'top_border': '3px'},
    }

    # Top border colors for different metrics (from Figma common.css)
    TOP_BORDER_COLORS = {
        'primary': '#b84405',      # Brand primary - primary metric
        'secondary': '#006398',    # Blue - secondary metric
        'success': '#137a48',      # Success green - positive metric
        'warning': '#d97706',      # Warning amber - warning metric
        'info': '#0c589c',         # Info blue - info metric
        'purple': '#8B5CF6',       # Purple - special metric
    }

    def __init__(
        self,
        title: str,
        value: str,
        subtitle: str = '',
        icon: str = '',
        variant: str = 'uc14',
        color: str = 'primary',
        trend: str = '',           # 'up', 'down', 'neutral'
        trend_value: str = '',
        classes: str = '',
    ):
        self.title = title
        self.value = value
        self.subtitle = subtitle
        self.icon = icon
        self.variant = variant
        self.color = color
        self.trend = trend
        self.trend_value = trend_value
        self.classes = classes
        self._card: Optional[ui.element] = None

    def __enter__(self):
        spec = self.VARIANT_SPECS.get(self.variant, self.VARIANT_SPECS['default'])
        top_color = self.TOP_BORDER_COLORS.get(self.color, self.TOP_BORDER_COLORS['primary'])

        card_classes = [
            'bg-white',
            f'rounded-[{spec["radius"]}]',
            'shadow-md',
            'border',
            'border-gray-100',
            'overflow-hidden',
            'p-4 sm:p-5',
            'flex',
            'flex-col',
            'justify-between',
            f'min-h-[{spec["height"]}]',
            self.classes,
        ]

        self._card = ui.element('div').classes(' '.join(card_classes))
        self._card.style(f'border-top: {spec["top_border"]} solid {top_color};')
        self._card.__enter__()

        # Header row with icon and trend
        with ui.row().classes('w-full items-start justify-between'):
            left_section = ui.column().classes('gap-1')
            left_section.__enter__()
            ui.label(self.title).classes(f'{Theme.TEXT_CAPTION} uppercase tracking-wider')
            if self.subtitle:
                ui.label(self.subtitle).classes(f'{Theme.TEXT_BODY_SM} text-gray-500')
            left_section.__exit__(None, None, None)

            right_section = ui.column().classes('items-end gap-1')
            right_section.__enter__()
            if self.icon:
                ui.icon(self.icon).classes(f'text-2xl text-gray-300')
            if self.trend:
                trend_color = {
                    'up': '#10B981',
                    'down': '#EF4444',
                    'neutral': '#6B7280',
                }.get(self.trend, '#6B7280')
                trend_icon = {'up': 'trending_up', 'down': 'trending_down', 'neutral': 'remove'}.get(self.trend, 'remove')
                with ui.row().classes('items-center gap-1'):
                    ui.icon(trend_icon).classes(f'text-xs text-[{trend_color}]')
                    if self.trend_value:
                        ui.label(self.trend_value).classes(f'{Theme.TEXT_CAPTION} font-medium text-[{trend_color}]')
            right_section.__exit__(None, None, None)

        # Main value
        ui.label(self.value).classes(f'{Theme.TEXT_3XL} font-extrabold text-gray-900')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._card:
            self._card.__exit__(exc_type, exc_val, exc_tb)


class FilterBar:
    """
    Filter/Search bar component based on Figma SVG specs.
    
    UC14 (Virtual Brand Management): y=274, h=64, bg=#F0F3FF, rx=12
    UC16 (Financial Dashboard): y=184, h=64, white bg, stroke #E2E8F0, rx=12
    
    Variants:
    - 'uc14': Light blue background (#F0F3FF), for brand management
    - 'uc16': White background with border, for financial reports
    - 'default': White background with border
    """

    VARIANT_SPECS = {
        'uc14': {
            'bg': '#f8f9fb',       # Updated to match Figma SUBTLE_BG
            'border': 'none',
            'height': '64px',
            'radius': '14px',      # Updated to match Figma RADIUS_LG
            'padding': 'px-4 sm:px-6',
        },
        'uc16': {
            'bg': '#FFFFFF',
            'border': '#e2e6ee',   # Updated to match Figma BORDER_LIGHT
            'height': '64px',
            'radius': '14px',      # Updated to match Figma RADIUS_LG
            'padding': 'px-4 sm:px-6',
        },
        'default': {
            'bg': '#FFFFFF',
            'border': '#e2e6ee',   # Updated to match Figma BORDER_LIGHT
            'height': '64px',
            'radius': '14px',      # Updated to match Figma RADIUS_LG
            'padding': 'px-4 sm:px-6',
        },
    }

    def __init__(
        self,
        variant: str = 'uc14',
        search_placeholder: str = 'Search...',
        search_width: str = 'w-full sm:w-[454px]',
        on_search: Callable = None,
        on_filter_change: Callable = None,
        filters: list[dict] = None,  # List of filter configs
        classes: str = '',
    ):
        self.variant = variant
        self.search_placeholder = search_placeholder
        self.search_width = search_width
        self.on_search = on_search
        self.on_filter_change = on_filter_change
        self.filters = filters or []
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._search_input: Optional[ui.element] = None
        self._filter_elements: dict = {}

    def __enter__(self):
        spec = self.VARIANT_SPECS.get(self.variant, self.VARIANT_SPECS['default'])

        container_classes = [
            'w-full',
            'flex',
            'flex-wrap',
            'items-center',
            'gap-3 sm:gap-4',
            f'bg-[{spec["bg"]}]',
            f'rounded-[{spec["radius"]}]',
            f'min-h-[{spec["height"]}]',
            spec['padding'],
            self.classes,
        ]

        if spec['border'] != 'none':
            container_classes.append('border')
            container_classes.append(f'border-[{spec["border"]}]')

        self._container = ui.element('div').classes(' '.join(container_classes))
        self._container.__enter__()

        # Search input
        self._search_input = ui.input(
            placeholder=self.search_placeholder,
            on_change=lambda e: self.on_search(e.value) if self.on_search else None
        ).classes(f'{self.search_width} {Theme.get_input_classes("md")} bg-white')

        # Filter dropdowns/inputs
        for filter_config in self.filters:
            self._render_filter(filter_config)

        return self

    def _render_filter(self, config: dict) -> None:
        """Render a single filter element based on config."""
        filter_type = config.get('type', 'select')
        label = config.get('label', '')
        placeholder = config.get('placeholder', '')
        options = config.get('options', {})
        value = config.get('value', None)
        width = config.get('width', 'w-full sm:w-[226px]')
        key = config.get('key', label.lower().replace(' ', '_'))

        if filter_type == 'select':
            element = ui.select(
                options=options,
                label=label,
                value=value,
                on_change=lambda e, k=key: self._on_filter_change(k, e.value)
            ).classes(f'{width} {Theme.get_input_classes("md")} bg-white')
        elif filter_type == 'input':
            element = ui.input(
                placeholder=placeholder,
                value=value,
                on_change=lambda e, k=key: self._on_filter_change(k, e.value)
            ).classes(f'{width} {Theme.get_input_classes("md")} bg-white')
        else:
            element = ui.select(
                options=options,
                label=label,
                value=value,
                on_change=lambda e, k=key: self._on_filter_change(k, e.value)
            ).classes(f'{width} {Theme.get_input_classes("md")} bg-white')

        self._filter_elements[key] = element

    def _on_filter_change(self, key: str, value: Any) -> None:
        """Handle filter change."""
        if self.on_filter_change:
            self.on_filter_change(key, value)

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def get_search_value(self) -> str:
        """Get current search value."""
        return self._search_input.value if self._search_input else ''

    def get_filter_values(self) -> dict:
        """Get all filter values."""
        return {key: elem.value for key, elem in self._filter_elements.items()}

    def set_search_value(self, value: str) -> None:
        """Set search value programmatically."""
        if self._search_input:
            self._search_input.value = value
            self._search_input.update()

    def set_filter_value(self, key: str, value: Any) -> None:
        """Set filter value programmatically."""
        if key in self._filter_elements:
            self._filter_elements[key].value = value
            self._filter_elements[key].update()


class StatusBadge:
    """
    Status badge component based on Figma SVG specs.
    
    UC14 Status Variants (updated to match Figma common.css):
    - Active: Green (#e6f6ee bg, #0f7a46 text)
    - Inactive: Gray (#f3f4f6 bg, #374151 text)
    - Archived: Gray (#f3f4f6 bg, #6b7280 text)
    - Draft: Blue (#e6f1fb bg, #0c589c text)

    UC16 Status Variants (updated to match Figma common.css):
    - Pending: Amber (#fff6e5 bg, #9c5a00 text)
    - In Transit: Blue (#e6f1fb bg, #0c589c text)
    - Delivered: Green (#e6f6ee bg, #0f7a46 text)
    - Completed: Green (#e6f6ee bg, #0f7a46 text)
    - Cancelled: Red (#fdecec bg, #b91c1c text)
    - Failed: Red (#fdecec bg, #b91c1c text)

    KDS Statuses (UC8)
    """

    # UC14 Brand Management Statuses - Updated to match Figma common.css
    UC14_STATUSES = {
        'active': {'bg': '#e6f6ee', 'text': '#0f7a46', 'icon': 'check_circle', 'label': 'Active'},
        'inactive': {'bg': '#f3f4f6', 'text': '#374151', 'icon': 'pause_circle', 'label': 'Inactive'},
        'archived': {'bg': '#f3f4f6', 'text': '#6b7280', 'icon': 'archive', 'label': 'Archived'},
        'draft': {'bg': '#e6f1fb', 'text': '#0c589c', 'icon': 'edit', 'label': 'Draft'},
    }

    # UC16 Financial/Delivery Statuses - Updated to match Figma common.css
    UC16_STATUSES = {
        'pending': {'bg': '#fff6e5', 'text': '#9c5a00', 'icon': 'schedule', 'label': 'Pending'},
        'in_transit': {'bg': '#e6f1fb', 'text': '#0c589c', 'icon': 'local_shipping', 'label': 'In Transit'},
        'delivered': {'bg': '#e6f6ee', 'text': '#0f7a46', 'icon': 'check_circle', 'label': 'Delivered'},
        'completed': {'bg': '#e6f6ee', 'text': '#0f7a46', 'icon': 'task_alt', 'label': 'Completed'},
        'cancelled': {'bg': '#fdecec', 'text': '#b91c1c', 'icon': 'cancel', 'label': 'Cancelled'},
        'failed': {'bg': '#fdecec', 'text': '#b91c1c', 'icon': 'error', 'label': 'Failed'},
    }

    # KDS Statuses (UC8) - Updated to match Figma common.css
    KDS_STATUSES = {
        'pending': {'bg': '#fff6e5', 'text': '#9c5a00', 'icon': 'schedule', 'label': 'Pending'},
        'cooking': {'bg': '#e6f1fb', 'text': '#0c589c', 'icon': 'restaurant', 'label': 'Cooking'},
        'ready': {'bg': '#e6f6ee', 'text': '#0f7a46', 'icon': 'check_circle', 'label': 'Ready'},
        'staged': {'bg': '#f3e8ff', 'text': '#8b5cf6', 'icon': 'inventory', 'label': 'Staged'},
        'completed': {'bg': '#e6f6ee', 'text': '#0f7a46', 'icon': 'task_alt', 'label': 'Completed'},
    }

    @classmethod
    def create(cls, status: str, variant: str = 'uc14', size: str = 'md', show_icon: bool = True) -> ui.element:
        """Create a status badge."""
        status_map = {
            'uc14': cls.UC14_STATUSES,
            'uc16': cls.UC16_STATUSES,
            'kds': cls.KDS_STATUSES,
        }
        statuses = status_map.get(variant, cls.UC14_STATUSES)
        config = statuses.get(status.lower(), statuses.get('active'))

        size_classes = {
            'sm': 'px-2 py-0.5 text-xs',
            'md': 'px-2.5 py-0.5 text-xs sm:text-sm',
            'lg': 'px-3 py-1 text-sm',
        }

        with ui.row().classes(
            f'inline-flex items-center gap-1.5 rounded-full '
            f'bg-[{config["bg"]}] text-[{config["text"]}] font-semibold '
            f'{size_classes.get(size, size_classes["md"])}'
        ) as badge:
            if show_icon:
                ui.icon(config['icon']).classes('text-base')
            ui.label(config['label'])
        return badge

    @classmethod
    def create_custom(cls, label: str, bg_color: str, text_color: str, icon: str = '', size: str = 'md') -> ui.element:
        """Create a custom status badge."""
        size_classes = {
            'sm': 'px-2 py-0.5 text-xs',
            'md': 'px-2.5 py-0.5 text-xs sm:text-sm',
            'lg': 'px-3 py-1 text-sm',
        }

        with ui.row().classes(
            f'inline-flex items-center gap-1.5 rounded-full '
            f'bg-[{bg_color}] text-[{text_color}] font-semibold '
            f'{size_classes.get(size, size_classes["md"])}'
        ) as badge:
            if icon:
                ui.icon(icon).classes('text-base')
            ui.label(label)
        return badge


class ModalBase:
    """
    Base modal/dialog component based on Figma SVG specs.
    
    Desktop: 520px max-width, 5px top border brand-primary, rx=14, scrim overlay
    Mobile: Full-width, rx=14 (top only), scrim overlay
    """

    DESKTOP_WIDTH = '520px'
    DESKTOP_MAX_HEIGHT = '90vh'
    MOBILE_MAX_HEIGHT = '90vh'
    BORDER_RADIUS = '14px'
    TOP_BORDER = '5px solid #b84405'

    def __init__(
        self,
        title: str = '',
        subtitle: str = '',
        width: str = None,
        max_height: str = None,
        persistent: bool = False,
        classes: str = '',
    ):
        self.title = title
        self.subtitle = subtitle
        self.width = width or self.DESKTOP_WIDTH
        self.max_height = max_height or self.DESKTOP_MAX_HEIGHT
        self.persistent = persistent
        self.classes = classes
        self._dialog: Optional[ui.element] = None
        self._card: Optional[ui.element] = None
        self._content: Optional[ui.element] = None

    def __enter__(self):
        self._dialog = ui.dialog()
        self._dialog.props(f'persistent={str(self.persistent).lower()}')

        with self._dialog:
            # Card with responsive width
            card_classes = [
                'w-full',
                f'max-w-[{self.width}]',
                f'max-h-[{self.max_height}]',
                f'rounded-[{self.BORDER_RADIUS}]',
                'overflow-hidden',
                'shadow-[0_18px_44px_rgba(15,23,42,0.24)]',
                self.classes,
            ]
            self._card = ui.card().classes(' '.join(card_classes))
            self._card.__enter__()

            # Add top border
            self._card.style(f'border-top: {self.TOP_BORDER};')

            # Header
            if self.title:
                with ui.row().classes('w-full items-start justify-between p-4 sm:p-6 border-b border-[#e2e6ee]'):
                    header_content = ui.column().classes('gap-1')
                    header_content.__enter__()
                    ui.label(self.title).classes(f'{Theme.TEXT_H5} font-semibold')
                    if self.subtitle:
                        ui.label(self.subtitle).classes(f'{Theme.TEXT_BODY_SM} text-gray-500')
                    header_content.__exit__(None, None, None)

                    # Close button
                    ui.button(icon='close', on_click=self.close).props('flat round dense').classes('text-gray-400 hover:text-gray-600')

            # Content area with scroll
            self._content = ui.column().classes('w-full p-4 sm:p-6 overflow-y-auto gap-4')
            self._content.__enter__()

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._content:
            self._content.__exit__(exc_type, exc_val, exc_tb)
        if self._card:
            self._card.__exit__(exc_type, exc_val, exc_tb)

    def open(self) -> None:
        """Open the modal."""
        if self._dialog:
            self._dialog.open()

    def close(self) -> None:
        """Close the modal."""
        if self._dialog:
            self._dialog.close()

    @property
    def content(self) -> ui.element:
        """Get the content container."""
        return self._content


class KPICard:
    """
    KPI Card component for dashboard metrics.
    Similar to MetricCard but with more dashboard-specific features.
    """

    def __init__(
        self,
        label: str,
        value: str,
        icon: str = '',
        color: str = 'primary',
        trend: str = '',           # 'up', 'down', 'neutral'
        trend_value: str = '',
        trend_label: str = '',     # e.g., 'vs last month'
        progress: float = None,    # 0-1 for progress bar
        progress_label: str = '',
        action: Callable = None,
        action_label: str = '',
        variant: str = 'default',  # 'default', 'compact', 'detailed'
        classes: str = '',
    ):
        self.label = label
        self.value = value
        self.icon = icon
        self.color = color
        self.trend = trend
        self.trend_value = trend_value
        self.trend_label = trend_label
        self.progress = progress
        self.progress_label = progress_label
        self.action = action
        self.action_label = action_label
        self.variant = variant
        self.classes = classes
        self._card: Optional[ui.element] = None

    def __enter__(self):
        color_map = {
            'primary': '#b84405',
            'secondary': '#006398',
            'success': '#137a48',
            'warning': '#d97706',
            'info': '#0c589c',
            'purple': '#8B5CF6',
        }
        top_color = color_map.get(self.color, color_map['primary'])

        variant_specs = {
            'default': {'padding': 'p-4 sm:p-5', 'min_height': '120px'},
            'compact': {'padding': 'p-3 sm:p-4', 'min_height': '100px'},
            'detailed': {'padding': 'p-5 sm:p-6', 'min_height': '148px'},
        }
        spec = variant_specs.get(self.variant, variant_specs['default'])

        card_classes = [
            'bg-white',
            'rounded-[14px]',
            'shadow-[0_2px_10px_rgba(15,23,42,0.05)]',
            'border',
            'border-[#e2e6ee]',
            'overflow-hidden',
            'flex',
            'flex-col',
            'justify-between',
            f'min-h-[{spec["min_height"]}]',
            spec['padding'],
            self.classes,
        ]

        self._card = ui.element('div').classes(' '.join(card_classes))
        self._card.style(f'border-top: 3px solid {top_color};')
        self._card.__enter__()

        # Header with label and icon
        with ui.row().classes('w-full items-start justify-between'):
            left = ui.column().classes('gap-1')
            left.__enter__()
            ui.label(self.label).classes(f'{Theme.TEXT_CAPTION} uppercase tracking-wider text-[#7a8494]')
            left.__exit__(None, None, None)

            right = ui.column().classes('items-end')
            right.__enter__()
            if self.icon:
                ui.icon(self.icon).classes(f'text-2xl text-[#cfd6e2]')
            right.__exit__(None, None, None)

        # Main value
        ui.label(self.value).classes(f'{Theme.TEXT_3XL} font-extrabold text-[#161a22]')

        # Trend
        if self.trend:
            trend_color = {
                'up': '#137a48',
                'down': '#b91c1c',
                'neutral': '#7a8494',
            }.get(self.trend, '#7a8494')
            trend_icon = {'up': 'trending_up', 'down': 'trending_down', 'neutral': 'remove'}.get(self.trend, 'remove')
            with ui.row().classes('items-center gap-1 mt-2'):
                ui.icon(trend_icon).classes(f'text-sm text-[{trend_color}]')
                if self.trend_value:
                    ui.label(self.trend_value).classes(f'{Theme.TEXT_SM} font-medium text-[{trend_color}]')
                if self.trend_label:
                    ui.label(self.trend_label).classes(f'{Theme.TEXT_CAPTION} text-[#7a8494]')

        # Progress bar
        if self.progress is not None:
            with ui.column().classes('w-full gap-1 mt-3'):
                with ui.row().classes('w-full justify-between'):
                    if self.progress_label:
                        ui.label(self.progress_label).classes(f'{Theme.TEXT_CAPTION} text-[#7a8494]')
                    ui.label(f'{int(self.progress * 100)}%').classes(f'{Theme.TEXT_CAPTION} font-medium text-[#4b5565]')
                ui.linear_progress(value=self.progress, show_value=False).classes('w-full h-1.5 rounded-full')
                ui.linear_progress(value=self.progress, show_value=False).style(f'--q-linear-progress-color: {top_color};')

        # Action button
        if self.action and self.action_label:
            ui.button(self.action_label, on_click=self.action).props('flat size=sm').classes(
                f'mt-3 text-sm font-medium text-[{top_color}] hover:bg-transparent'
            )

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._card:
            self._card.__exit__(exc_type, exc_val, exc_tb)


# =============================================================================
# DATA TABLE COLUMN CONFIGURATIONS
# =============================================================================

class DataTableColumns:
    """Predefined column configurations for data tables."""

    @staticmethod
    def brand_management() -> list[dict]:
        """Columns for UC14 Brand Management table."""
        return [
            {'name': 'select', 'label': '', 'field': 'select', 'align': 'center', 'sortable': False, 'headerClasses': 'w-12', 'classes': 'w-12'},
            {'name': 'name', 'label': 'Brand Name', 'field': 'name', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-medium'},
            {'name': 'id', 'label': 'ID', 'field': 'id', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'text-sm text-gray-500'},
            {'name': 'category', 'label': 'Category', 'field': 'category', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'hub', 'label': 'Hub', 'field': 'hub', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'hidden md:table-cell'},
            {'name': 'items', 'label': 'Items', 'field': 'items', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-24'},
            {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-32'},
            {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'center', 'sortable': False, 'headerClasses': 'w-24', 'classes': 'w-24'},
        ]

    @staticmethod
    def financial_reports() -> list[dict]:
        """Columns for UC16 Financial Reports table."""
        return [
            {'name': 'period', 'label': 'Period', 'field': 'period', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'revenue', 'label': 'Revenue', 'field': 'revenue', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono font-medium'},
            {'name': 'orders', 'label': 'Orders', 'field': 'orders', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono'},
            {'name': 'avg_order', 'label': 'Avg Order', 'field': 'avg_order', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono'},
            {'name': 'cash_collected', 'label': 'Cash Collected', 'field': 'cash_collected', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono font-medium text-green-700'},
            {'name': 'variance', 'label': 'Variance', 'field': 'variance', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono font-medium'},
            {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'center', 'sortable': False, 'headerClasses': 'w-24', 'classes': 'w-24'},
        ]

    @staticmethod
    def kitchen_orders() -> list[dict]:
        """Columns for UC8 Kitchen Orders table."""
        return [
            {'name': 'ticket', 'label': 'Ticket', 'field': 'ticket', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'items', 'label': 'Items', 'field': 'items', 'align': 'left', 'sortable': False, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-32'},
            {'name': 'time', 'label': 'Time', 'field': 'time', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-28'},
            {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'center', 'sortable': False, 'headerClasses': 'w-36', 'classes': 'w-36'},
        ]

    @staticmethod
    def delivery_jobs() -> list[dict]:
        """Columns for UC10 Delivery Jobs table."""
        return [
            {'name': 'order_id', 'label': 'Order ID', 'field': 'order_id', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono text-sm'},
            {'name': 'customer', 'label': 'Customer', 'field': 'customer', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'address', 'label': 'Address', 'field': 'address', 'align': 'left', 'sortable': False, 'headerClasses': 'font-medium text-gray-700', 'classes': 'hidden md:table-cell'},
            {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-32'},
            {'name': 'cod_amount', 'label': 'COD', 'field': 'cod_amount', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono font-medium text-green-700'},
            {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'center', 'sortable': False, 'headerClasses': 'w-28', 'classes': 'w-28'},
        ]

    @staticmethod
    def customer_orders() -> list[dict]:
        """Columns for UC1/UC3 Customer Orders table."""
        return [
            {'name': 'order_id', 'label': 'Order ID', 'field': 'order_id', 'align': 'left', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono text-sm'},
            {'name': 'items', 'label': 'Items', 'field': 'items', 'align': 'left', 'sortable': False, 'headerClasses': 'font-medium text-gray-700'},
            {'name': 'total', 'label': 'Total', 'field': 'total', 'align': 'right', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'font-mono font-medium'},
            {'name': 'status', 'label': 'Status', 'field': 'status', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'w-32'},
            {'name': 'created', 'label': 'Created', 'field': 'created', 'align': 'center', 'sortable': True, 'headerClasses': 'font-medium text-gray-700', 'classes': 'hidden sm:table-cell'},
            {'name': 'actions', 'label': '', 'field': 'actions', 'align': 'center', 'sortable': False, 'headerClasses': 'w-24', 'classes': 'w-24'},
        ]


# =============================================================================
# RESPONSIVE TABLE ROW RENDERER (Mobile Cards / Desktop Table)
# =============================================================================

class ResponsiveDataTable:
    """
    Responsive data table that renders as cards on mobile and table on desktop.
    Based on UC14 and UC16 patterns from Figma.
    """

    def __init__(
        self,
        columns: list[dict],
        rows: list[dict],
        row_renderer: Callable[[dict, ui.element], None],
        card_renderer: Callable[[dict, ui.element], None],
        empty_message: str = 'No data available',
        classes: str = 'w-full',
    ):
        self.columns = columns
        self.rows = rows
        self.row_renderer = row_renderer
        self.card_renderer = card_renderer
        self.empty_message = empty_message
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._table: Optional[ui.element] = None
        self._cards_container: Optional[ui.element] = None

    def build(self) -> ui.element:
        """Build the responsive table."""
        self._container = ui.column().classes(self.classes)
        self._container.__enter__()

        # Desktop table (hidden on mobile)
        if self.rows:
            self._table = ui.table(
                columns=self.columns,
                rows=self.rows,
                row_key='id'
            ).classes('hidden lg:block w-full')
            self._table.style(f'''
                --q-table-header-bg: {Theme.SUBTLE_BG};
                --q-table-header-color: {Theme.TEXT_PRIMARY};
                --q-table-row-hover-bg: {Theme.SUBTLE_BG};
            ''')
            # Add custom row slots for actions, status badges, etc.
            for col in self.columns:
                if col['name'] in ('actions', 'status', 'category'):
                    self._table.add_slot(f'body-cell-{col["name"]}', self._make_cell_slot(col['name']))

        # Mobile cards (hidden on desktop)
        self._cards_container = ui.column().classes('lg:hidden w-full gap-3')
        self._cards_container.__enter__()
        if not self.rows:
            ui.label(self.empty_message).classes('text-center text-[#7a8494] py-8')
        else:
            for row in self.rows:
                with ui.element('div').classes(f'{Theme.CARD_BASE} {Theme.CARD_PADDING}') as card:
                    card.style(f'border-top: 3px solid {Theme.PRIMARY};')
                    self.card_renderer(row, card)
        self._cards_container.__exit__(None, None, None)

        self._container.__exit__(None, None, None)
        return self._container

    def _make_cell_slot(self, col_name: str) -> str:
        """Generate a slot template for a column."""
        return f'''
        <q-td key="{col_name}" :props="props">
            <div class="q-table__cell-content">
                <span v-if="props.row._cell_{col_name}" v-html="props.row._cell_{col_name}"></span>
                <span v-else>{{ props.value }}</span>
            </div>
        </q-td>
        '''

    def update_rows(self, rows: list[dict]) -> None:
        """Update rows and rebuild."""
        self.rows = rows
        if self._table:
            self._table.rows = rows
            self._table.update()
        if self._cards_container:
            self._cards_container.clear()
            with self._cards_container:
                if not rows:
                    ui.label(self.empty_message).classes('text-center text-[#7a8494] py-8')
                else:
                    for row in rows:
                        with ui.element('div').classes(f'{Theme.CARD_BASE} {Theme.CARD_PADDING}') as card:
                            card.style(f'border-top: 3px solid {Theme.PRIMARY};')
                            self.card_renderer(row, card)


# =============================================================================
# NEW SCREEN COMPONENTS - Based on Updated Figma Designs
# =============================================================================

class CustomerRegistrationScreen:
    """
    Customer Registration Screen component matching figma/screens/customer-registration.html
    
    Features:
    - 440px max-width card with 4px gradient top accent (brand-primary to info-text)
    - Center badge (40px circle, brand-soft bg, brand-border, brand-primary text)
    - Account type dropdown, full name display, password masked, phone input with +84 flag
    - KDS sync callout (brand-soft bg, brand-border, brand-primary strong text)
    - Full-width primary button (12px padding, 13px font)
    - Terms links and login link
    - Hub footer pill with success dot
    """

    def __init__(
        self,
        on_submit: Callable = None,
        on_login_click: Callable = None,
        on_terms_click: Callable = None,
        on_privacy_click: Callable = None,
        classes: str = '',
    ):
        self.on_submit = on_submit
        self.on_login_click = on_login_click
        self.on_terms_click = on_terms_click
        self.on_privacy_click = on_privacy_click
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._form_fields: dict = {}

    def __enter__(self):
        # Main container with decorative backdrop
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Decorative backdrop
        DecorativeBackdrop.create()

        # Centered card container
        with ui.column().classes('w-full min-h-screen flex items-center justify-center px-4 py-8 sm:py-12'):
            # Registration card - 440px max-width
            with ui.element('div').classes(
                f'w-full max-w-[440px] bg-white rounded-[14px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as card:
                card.__enter__()

                # Gradient top accent (4px) - brand-primary to info-text
                card.style(f'''
                    position: relative;
                ''')
                ui.html(f'''
                    <div style="
                        position: absolute;
                        top: 0;
                        left: 0;
                        right: 0;
                        height: 4px;
                        background: {Theme.GRADIENT_TOP_ACCENT};
                        border-radius: 14px 14px 0 0;
                    "></div>
                ''')

                # Card content
                with ui.column().classes('w-full p-6 sm:p-8 gap-6'):

                    # Center badge - 40px circle
                    with ui.row().classes('w-full justify-center -mt-8 mb-4'):
                        ui.html(f'''
                            <div style="
                                width: 40px;
                                height: 40px;
                                border-radius: 50%;
                                background: {Theme.PRIMARY_SOFT};
                                border: 1px solid {Theme.PRIMARY_BORDER};
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                color: {Theme.PRIMARY};
                                font-size: 14px;
                                font-weight: 800;
                            ">SB</div>
                        ''')

                    # Title
                    ui.label('Create Your Account').classes(
                        f'text-center {Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                    )

                    # Subtitle
                    ui.label('Join SaigonBite and start ordering').classes(
                        f'text-center {Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                    )

                    # Account type dropdown
                    with ui.column().classes('w-full gap-2'):
                        ui.label('Account Type').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        account_type = ui.select(
                            options={
                                'customer': 'Customer',
                                'restaurant': 'Restaurant Partner',
                                'driver': 'Delivery Driver',
                            },
                            label='Account Type',
                            value='customer',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        account_type.props('outlined dense')
                        self._form_fields['account_type'] = account_type

                    # Full name
                    with ui.column().classes('w-full gap-2'):
                        ui.label('Full Name').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        full_name = ui.input(
                            label='Full Name',
                            placeholder='Enter your full name',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        full_name.props('outlined dense')
                        self._form_fields['full_name'] = full_name

                    # Password
                    with ui.column().classes('w-full gap-2'):
                        ui.label('Password').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        password = ui.input(
                            label='Password',
                            placeholder='Create a password',
                            password=True,
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        password.props('outlined dense')
                        self._form_fields['password'] = password

                    # Phone with +84 flag
                    with ui.column().classes('w-full gap-2'):
                        ui.label('Phone Number').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        with ui.row().classes('w-full items-center gap-2'):
                            # +84 prefix with VN flag
                            ui.html(f'''
                                <div style="
                                    display: flex;
                                    align-items: center;
                                    gap: 6px;
                                    padding: 0 12px;
                                    height: 48px;
                                    background: {Theme.SUBTLE_BG};
                                    border: 1px solid {Theme.BORDER_LIGHT};
                                    border-radius: 6px;
                                    color: {Theme.TEXT_PRIMARY};
                                    font-weight: 600;
                                    font-size: 14px;
                                ">
                                    <span style="font-size: 18px;">🇻🇳</span>
                                    <span>+84</span>
                                </div>
                            ''')
                            phone = ui.input(
                                placeholder='Phone number',
                            ).classes(f'flex-1 {Theme.get_input_classes("md")} bg-white')
                            phone.props('outlined dense')
                            self._form_fields['phone'] = phone

                    # KDS Sync callout
                    ui.html(f'''
                        <div style="
                            display: flex;
                            align-items: flex-start;
                            gap: 10px;
                            padding: 12px 14px;
                            background: {Theme.PRIMARY_SOFT};
                            border: 1px solid {Theme.PRIMARY_BORDER};
                            border-radius: 10px;
                            color: {Theme.TEXT_PRIMARY};
                        ">
                            <div style="
                                flex-shrink: 0;
                                width: 20px;
                                height: 20px;
                                border-radius: 50%;
                                background: {Theme.PRIMARY};
                                display: flex;
                                align-items: center;
                                justify-content: center;
                                color: white;
                                font-size: 10px;
                                font-weight: 800;
                                margin-top: 2px;
                            ">!</div>
                            <div style="flex: 1;">
                                <div style="font-weight: 700; font-size: 12px; color: {Theme.PRIMARY};">
                                    KDS SYNC ENABLED
                                </div>
                                <div style="font-size: 11px; line-height: 1.5; margin-top: 2px;">
                                    Orders will sync automatically to Kitchen Display System.
                                </div>
                            </div>
                        </div>
                    ''')

                    # Submit button - Full width, 12px padding, 13px font
                    def handle_submit():
                        if self.on_submit:
                            values = {k: v.value for k, v in self._form_fields.items()}
                            self.on_submit(values)

                    ui.button('Create Account', on_click=handle_submit).classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                    # Terms and privacy links
                    with ui.row().classes('w-full justify-center gap-4 text-xs text-[{Theme.TEXT_MUTED}]'):
                        ui.link('Terms of Service', target='_blank').classes(f'text-[{Theme.PRIMARY}] hover:underline').on('click', lambda: self.on_terms_click() if self.on_terms_click else None)
                        ui.label('·').classes(f'text-[{Theme.TEXT_MUTED}]')
                        ui.link('Privacy Policy', target='_blank').classes(f'text-[{Theme.PRIMARY}] hover:underline').on('click', lambda: self.on_privacy_click() if self.on_privacy_click else None)

                    # Login link
                    with ui.row().classes('w-full justify-center gap-1 text-sm text-[{Theme.TEXT_SECONDARY}]'):
                        ui.label("Already have an account?")
                        ui.link('Sign in', target='_blank').classes(f'text-[{Theme.PRIMARY}] font-semibold hover:underline').on('click', lambda: self.on_login_click() if self.on_login_click else None)

                    # Hub footer pill with success dot
                    ui.html(f'''
                        <div style="
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            gap: 8px;
                            margin-top: 16px;
                            padding: 8px 16px;
                            background: {Theme.SUCCESS_BG};
                            border: 1px solid {Theme.SUCCESS_BORDER};
                            border-radius: 999px;
                            color: {Theme.SUCCESS_TEXT};
                            font-size: 11px;
                            font-weight: 700;
                            text-transform: uppercase;
                            letter-spacing: 0.04em;
                        ">
                            <span style="
                                width: 6px;
                                height: 6px;
                                border-radius: 50%;
                                background: {Theme.SUCCESS_TEXT};
                            "></span>
                            <span>HUB: SGN-CENTRAL · SYNC ACTIVE</span>
                        </div>
                    ''')

                card.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def get_values(self) -> dict:
        """Get all form values."""
        return {k: v.value for k, v in self._form_fields.items()}


class VerifyOTPScreen:
    """
    Verify OTP Screen component matching figma/screens/verify-otp.html
    
    Features:
    - 420px max-width card, 4px top border brand-primary
    - 6-digit OTP input boxes (46px height, active-box highlight)
    - Resend row with ghost button
    - Full-width primary verify button
    - Stepper strip at bottom
    """

    def __init__(
        self,
        on_verify: Callable = None,
        on_resend: Callable = None,
        on_back: Callable = None,
        classes: str = '',
    ):
        self.on_verify = on_verify
        self.on_resend = on_resend
        self.on_back = on_back
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._otp_inputs: list = []

    def __enter__(self):
        # Main container
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Decorative backdrop
        DecorativeBackdrop.create()

        # Centered card container
        with ui.column().classes('w-full min-h-screen flex items-center justify-center px-4 py-8 sm:py-12'):
            # OTP card - 420px max-width
            with ui.element('div').classes(
                f'w-full max-w-[420px] bg-white rounded-[14px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as card:
                card.__enter__()

                # Top border (4px) brand-primary
                card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                # Card content
                with ui.column().classes('w-full p-6 sm:p-8 gap-6'):

                    # Title
                    ui.label('Verify Your Phone').classes(
                        f'text-center {Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                    )

                    # Subtitle
                    ui.label('Enter the 6-digit code sent to your phone').classes(
                        f'text-center {Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                    )

                    # OTP Input boxes - 6 boxes, 46px height
                    with ui.row().classes('w-full justify-center gap-2'):
                        for i in range(6):
                            otp_input = ui.input(
                                placeholder='',
                                value='',
                            ).classes(
                                f'w-10 sm:w-12 h-[46px] text-center text-xl font-bold '
                                f'bg-[{Theme.SUBTLE_BG}] border border-[{Theme.BORDER_LIGHT}] rounded-[6px] '
                                f'focus:outline-none focus:ring-2 focus:ring-[{Theme.PRIMARY}] focus:border-transparent '
                                f'transition-all duration-200'
                            )
                            otp_input.props('maxlength=1')
                            self._otp_inputs.append(otp_input)

                    # Resend row
                    with ui.row().classes('w-full justify-center items-center gap-2 text-sm'):
                        ui.label("Didn't receive the code?").classes(f'text-[{Theme.TEXT_SECONDARY}]')
                        ui.button('Resend', on_click=lambda: self.on_resend() if self.on_resend else None).props('flat').classes(
                            f'text-[{Theme.PRIMARY}] font-semibold hover:bg-[{Theme.PRIMARY_SOFT}] rounded-[6px] px-3 py-1'
                        )

                    # Verify button - Full width primary
                    def handle_verify():
                        if self.on_verify:
                            otp_code = ''.join([inp.value or '' for inp in self._otp_inputs])
                            self.on_verify(otp_code)

                    ui.button('Verify Code', on_click=handle_verify).classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                    # Stepper strip at bottom
                    with ui.row().classes('w-full justify-center gap-1 mt-4'):
                        steps = [
                            {'label': 'Phone', 'active': False, 'completed': True},
                            {'label': 'OTP', 'active': True, 'completed': False},
                            {'label': 'Profile', 'active': False, 'completed': False},
                            {'label': 'Done', 'active': False, 'completed': False},
                        ]
                        for i, step in enumerate(steps):
                            with ui.column().classes('items-center gap-1'):
                                # Circle
                                if step['completed']:
                                    circle_color = Theme.SUCCESS
                                    circle_icon = 'check'
                                elif step['active']:
                                    circle_color = Theme.PRIMARY
                                    circle_icon = str(i + 1)
                                else:
                                    circle_color = Theme.BORDER_MEDIUM
                                    circle_icon = str(i + 1)

                                ui.html(f'''
                                    <div style="
                                        width: 28px;
                                        height: 28px;
                                        border-radius: 50%;
                                        background: {circle_color};
                                        display: flex;
                                        align-items: center;
                                        justify-content: center;
                                        color: white;
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">{circle_icon}</div>
                                ''')
                                # Label
                                label_color = Theme.TEXT_PRIMARY if step['active'] or step['completed'] else Theme.TEXT_MUTED
                                label_weight = '700' if step['active'] else '500'
                                ui.label(step['label']).classes(f'text-xs').style(f'color: {label_color}; font-weight: {label_weight};')

                                # Connector line (except last)
                                if i < len(steps) - 1:
                                    line_color = Theme.SUCCESS if step['completed'] else Theme.BORDER_MEDIUM
                                    ui.html(f'''
                                        <div style="
                                            width: 40px;
                                            height: 2px;
                                            background: {line_color};
                                            margin-top: -14px;
                                            z-index: -1;
                                        "></div>
                                    ''')

                card.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)

    def get_otp_code(self) -> str:
        """Get the combined OTP code from all inputs."""
        return ''.join([inp.value or '' for inp in self._otp_inputs])


class AddVirtualBrandModal:
    """
    Add New Virtual Brand Modal component matching figma/screens/add-new-virtual-brand-modal.html
    
    Features:
    - 520px max-width, 5px top border brand-primary, rx=14
    - Header with HUB badge (warning), title, subtitle, ghost close button
    - Name/code grid (1.7fr/1fr), cuisine select, hub select (with load %)
    - Footer with ghost cancel, primary create button with plus icon
    """

    def __init__(
        self,
        on_create: Callable = None,
        on_cancel: Callable = None,
        cuisine_options: dict = None,
        hub_options: dict = None,
        classes: str = '',
    ):
        self.on_create = on_create
        self.on_cancel = on_cancel
        self.cuisine_options = cuisine_options or {
            'vietnamese': 'Vietnamese',
            'thai': 'Thai',
            'korean': 'Korean',
            'japanese': 'Japanese',
            'chinese': 'Chinese',
            'western': 'Western',
            'dessert': 'Dessert & Cafe',
            'healthy': 'Healthy & Salad',
        }
        self.hub_options = hub_options or {
            'sgn-central': 'SGN-CENTRAL (78% load)',
            'sgn-north': 'SGN-NORTH (45% load)',
            'sgn-south': 'SGN-SOUTH (62% load)',
            'hn-central': 'HN-CENTRAL (89% load)',
        }
        self.classes = classes
        self._dialog: Optional[ui.element] = None
        self._form_fields: dict = {}

    def __enter__(self):
        self._dialog = ui.dialog()
        self._dialog.props('persistent')

        with self._dialog:
            # Modal card - 520px max-width, 5px top border, rx=14
            with ui.element('div').classes(
                f'w-full max-w-[520px] bg-white rounded-[14px] '
                f'shadow-[0_18px_44px_rgba(15,23,42,0.24)] overflow-hidden'
            ) as card:
                card.__enter__()
                card.style(f'border-top: 5px solid {Theme.PRIMARY};')

                # Header
                with ui.row().classes('w-full items-start justify-between p-4 sm:p-5 border-b border-[#e2e6ee]'):
                    # Left side - HUB badge + title + subtitle
                    with ui.row().classes('items-center gap-3'):
                        # HUB badge (warning)
                        ui.html(f'''
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                gap: 4px;
                                padding: 4px 10px;
                                background: {Theme.WARNING_BG};
                                border: 1px solid {Theme.WARNING_BG};
                                border-radius: 999px;
                                color: {Theme.WARNING_TEXT};
                                font-size: 10px;
                                font-weight: 800;
                                text-transform: uppercase;
                                letter-spacing: 0.04em;
                            ">
                                HUB
                            </span>
                        ''')
                        with ui.column().classes('gap-0.5'):
                            ui.label('Add New Virtual Brand').classes(
                                f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                            )
                            ui.label('Create a new virtual brand for your kitchen').classes(
                                f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                            )

                    # Close button (ghost)
                    ui.button(icon='close', on_click=self.close).props('flat round dense').classes(
                        f'text-[{Theme.TEXT_MUTED}] hover:text-[{Theme.TEXT_PRIMARY}] hover:bg-[{Theme.MUTED_BG}]'
                    )

                # Body
                with ui.column().classes('w-full p-4 sm:p-5 gap-4'):

                    # Brand Name (1.7fr) + Brand Code (1fr)
                    with ui.row().classes('w-full gap-3'):
                        # Brand Name
                        with ui.column().classes('flex-1 min-w-0 gap-1.5'):
                            ui.label('Brand Name *').classes(
                                f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                            )
                            name = ui.input(
                                placeholder='Enter brand name',
                            ).classes(f'{Theme.get_input_classes("md")} bg-white')
                            name.props('outlined dense')
                            self._form_fields['name'] = name

                        # Brand Code
                        with ui.column().classes('w-[140px] gap-1.5'):
                            ui.label('Brand Code *').classes(
                                f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                            )
                            code = ui.input(
                                placeholder='CODE',
                            ).classes(f'{Theme.get_input_classes("md")} bg-white text-uppercase')
                            code.props('outlined dense maxlength=4')
                            self._form_fields['code'] = code

                    # Cuisine Type
                    with ui.column().classes('w-full gap-1.5'):
                        ui.label('Cuisine Type *').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        cuisine = ui.select(
                            options=self.cuisine_options,
                            label='Cuisine Type',
                            value='vietnamese',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        cuisine.props('outlined dense')
                        self._form_fields['cuisine'] = cuisine

                    # Hub Assignment
                    with ui.column().classes('w-full gap-1.5'):
                        ui.label('Hub Assignment *').classes(
                            f'{Theme.TEXT_CAPTION} font-semibold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        hub = ui.select(
                            options=self.hub_options,
                            label='Hub Assignment',
                            value='sgn-central',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        hub.props('outlined dense')
                        self._form_fields['hub'] = hub

                # Footer
                with ui.row().classes('w-full justify-end gap-3 p-4 sm:p-5 border-t border-[#e2e6ee] bg-white'):
                    ui.button('Cancel', on_click=self._handle_cancel).props('flat').classes(
                        f'px-4 py-2 text-sm font-medium text-[{Theme.PRIMARY}] hover:bg-[{Theme.PRIMARY_SOFT}] rounded-[10px]'
                    )
                    ui.button('Create Brand', on_click=self._handle_create, icon='add').classes(
                        f'{Theme.get_button_classes("primary", "md", False)} px-5 py-2 text-sm gap-2'
                    ).style('font-size: 12.5px;')

                card.__exit__(None, None, None)

        return self

    def _handle_create(self):
        if self.on_create:
            values = {k: v.value for k, v in self._form_fields.items()}
            self.on_create(values)
        self.close()

    def _handle_cancel(self):
        if self.on_cancel:
            self.on_cancel()
        self.close()

    def open(self):
        if self._dialog:
            self._dialog.open()

    def close(self):
        if self._dialog:
            self._dialog.close()


class AddMenuItemModal:
    """
    Add Menu Item Modal component matching figma/screens/add-menu-item-modal.html
    
    Features:
    - 480px max-width, 5px top border brand-primary, rx=14
    - Header with SB icon badge, title, subtitle, ghost close button
    - Dish name input, description textarea, kitchen station select, price input with VND suffix
    - Footer with ghost cancel, primary add button with plus icon
    """

    def __init__(
        self,
        on_add: Callable = None,
        on_cancel: Callable = None,
        station_options: dict = None,
        classes: str = '',
    ):
        self.on_add = on_add
        self.on_cancel = on_cancel
        self.station_options = station_options or {
            'broth': 'BROTH',
            'grill': 'GRILL',
            'assembly': 'ASSEMBLY',
        }
        self.classes = classes
        self._dialog: Optional[ui.element] = None
        self._form_fields: dict = {}

    def __enter__(self):
        self._dialog = ui.dialog()
        self._dialog.props('persistent')

        with self._dialog:
            # Modal card - 480px max-width, 5px top border, rx=14
            with ui.element('div').classes(
                f'w-full max-w-[480px] bg-white rounded-[14px] '
                f'shadow-[0_18px_44px_rgba(15,23,42,0.24)] overflow-hidden'
            ) as card:
                card.__enter__()
                card.style(f'border-top: 5px solid {Theme.PRIMARY};')

                # Header
                with ui.row().classes('w-full items-start justify-between p-4 sm:p-5 border-b border-[#e2e6ee] bg-[#f8f9fb]'):
                    # Left side - SB icon badge + title + subtitle
                    with ui.row().classes('items-center gap-3'):
                        # SB icon badge
                        ui.html(f'''
                            <div style="
                                width: 36px;
                                height: 36px;
                                border-radius: 6px;
                                background: {Theme.PRIMARY_SOFT};
                                border: 1px solid {Theme.PRIMARY_BORDER};
                                color: {Theme.PRIMARY};
                                font-size: 12px;
                                font-weight: 800;
                                display: inline-flex;
                                align-items: center;
                                justify-content: center;
                                flex-shrink: 0;
                            ">SB</div>
                        ''')
                        with ui.column().classes('gap-0.5'):
                            ui.label('Add Menu Item').classes(
                                f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                            )
                            ui.label('CLOUD KITCHEN ROUTING & STATION ALLOCATION').classes(
                                f'text-[10.5px] font-extrabold text-[{Theme.PRIMARY}] uppercase tracking-wider'
                            )

                    # Close button (ghost)
                    ui.button(icon='close', on_click=self.close).props('flat round dense').classes(
                        f'text-[{Theme.TEXT_MUTED}] hover:text-[{Theme.TEXT_PRIMARY}] hover:bg-[{Theme.MUTED_BG}] p-1'
                    )

                # Body
                with ui.column().classes('w-full p-4 sm:p-5 gap-4'):

                    # Dish Name
                    with ui.column().classes('w-full gap-1.5'):
                        ui.label('DISH NAME *').classes(
                            f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        name = ui.input(
                            placeholder='Dish name',
                            value='Phở Bò Đặc Biệt',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white')
                        name.props('outlined dense')
                        self._form_fields['name'] = name

                    # Dish Description
                    with ui.column().classes('w-full gap-1.5'):
                        ui.label('DISH DESCRIPTION').classes(
                            f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                        )
                        desc = ui.textarea(
                            placeholder='Describe the dish...',
                            value='Traditional 12-hour slow-simmered beef bone broth served with artisanal rice noodles, rare flank steak, and fresh Saigon aromatic herbs.',
                        ).classes(f'{Theme.get_input_classes("md")} bg-white min-h-[74px] resize-y')
                        desc.props('outlined dense')
                        desc.style('font-family: inherit; font-size: 13px; line-height: 1.45;')
                        self._form_fields['description'] = desc

                    # Two column: Kitchen Station + Base Price
                    with ui.row().classes('w-full gap-3'):
                        # Kitchen Station
                        with ui.column().classes('flex-1 gap-1.5'):
                            ui.label('KITCHEN STATION *').classes(
                                f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                            )
                            station = ui.select(
                                options=self.station_options,
                                label='Kitchen Station',
                                value='broth',
                            ).classes(f'{Theme.get_input_classes("md")} bg-white')
                            station.props('outlined dense')
                            station.style('font-weight: 700;')
                            self._form_fields['station'] = station

                        # Base Price (VND)
                        with ui.column().classes('flex-1 gap-1.5'):
                            ui.label('BASE PRICE (VND) *').classes(
                                f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]'
                            )
                            with ui.element('div').classes(
                                f'relative flex items-center bg-[{Theme.SUBTLE_BG}] border border-[{Theme.BORDER_LIGHT}] rounded-[6px]'
                            ) as price_wrap:
                                price_wrap.__enter__()
                                price = ui.input(
                                    placeholder='0',
                                    value='65000',
                                ).classes(
                                    f'w-full bg-transparent border-none outline-none px-4 py-2.5 '
                                    f'font-[{Theme.FONT_MONO}] font-extrabold text-[13.5px] text-[{Theme.TEXT_PRIMARY}]'
                                )
                                price.props('dense')
                                ui.html(f'''
                                    <span style="
                                        font-size: 10.5px;
                                        font-weight: 800;
                                        color: {Theme.TEXT_MUTED};
                                        padding-right: 10px;
                                    ">VND</span>
                                ''')
                                price_wrap.__exit__(None, None, None)
                            self._form_fields['price'] = price

                # Footer
                with ui.row().classes('w-full justify-end gap-3 p-4 sm:p-5 border-t border-[#e2e6ee] bg-white'):
                    ui.button('Cancel', on_click=self._handle_cancel).props('flat').classes(
                        f'px-4 py-2 text-sm font-medium text-[{Theme.PRIMARY}] hover:bg-[{Theme.PRIMARY_SOFT}] rounded-[10px]'
                    ).style('font-size: 12.5px;')
                    ui.button('Add Menu Item', on_click=self._handle_add, icon='add').classes(
                        f'{Theme.get_button_classes("primary", "md", False)} px-5 py-2 text-sm gap-2'
                    ).style('font-size: 12.5px;')

                card.__exit__(None, None, None)

        return self

    def _handle_add(self):
        if self.on_add:
            values = {k: v.value for k, v in self._form_fields.items()}
            self.on_add(values)
        self.close()

    def _handle_cancel(self):
        if self.on_cancel:
            self.on_cancel()
        self.close()

    def open(self):
        if self._dialog:
            self._dialog.open()

    def close(self):
        if self._dialog:
            self._dialog.close()


# =============================================================================
# ADDITIONAL SCREEN COMPONENTS - Based on Remaining Figma Designs
# =============================================================================

class DeliveryAddressesScreen:
    """
    Delivery Addresses Management Screen component matching figma/screens/delivery-addresses-management.html

    Features:
    - 820px max-width page wrapper
    - Address form with street, ward/district dropdowns, location type pills (HOME/OFFICE/OTHER)
    - Delivery note textarea with character counter
    - Default address checkbox
    - Save button with info background (#0c589c)
    - Kitchen Express Guarantee banner
    - Dispatch Radius Map with circular visualization
    - Saved addresses list with default/archive badges
    - Finalize bar with continue button
    """

    def __init__(
        self,
        on_save: Callable = None,
        on_add_new: Callable = None,
        on_edit: Callable = None,
        on_archive: Callable = None,
        on_set_default: Callable = None,
        on_continue: Callable = None,
        classes: str = '',
    ):
        self.on_save = on_save
        self.on_add_new = on_add_new
        self.on_edit = on_edit
        self.on_archive = on_archive
        self.on_set_default = on_set_default
        self.on_continue = on_continue
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._form_fields: dict = {}

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Decorative backdrop
        DecorativeBackdrop.create()

        # Page wrapper - 820px max-width
        with ui.column().classes('w-full max-w-[820px] mx-auto px-4 sm:px-5 py-6 sm:py-8'):
            # Breadcrumb
            ui.html(f'''
                <div style="
                    font-size: 11px;
                    font-weight: 800;
                    color: {Theme.PRIMARY};
                    letter-spacing: 0.04em;
                    text-transform: uppercase;
                    margin-bottom: 6px;
                ">
                    <span style="
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                        width: 20px;
                        height: 20px;
                        background: {Theme.DANGER};
                        color: white;
                        border-radius: 4px;
                        font-size: 10px;
                        margin-right: 4px;
                    ">1</span>
                    ĐẶT MÓN &amp; GIAO HÀNG &rsaquo; CHỌN ĐỊA CHỈ &rsaquo; TÍNH GIÁ &amp; THANH TOÁN
                </div>
            ''')

            # Page title
            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 mb-4'):
                ui.label('Place an Order').classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                ui.html(f'''
                    <span style="
                        display: inline-flex;
                        align-items: center;
                        gap: 4px;
                        padding: 4px 10px;
                        background: {Theme.SUCCESS_BG};
                        border: 1px solid {Theme.SUCCESS_BORDER};
                        border-radius: 999px;
                        color: {Theme.SUCCESS_TEXT};
                        font-size: 11px;
                        font-weight: 700;
                    ">
                        <span style="
                            width: 6px;
                            height: 6px;
                            border-radius: 50%;
                            background: {Theme.SUCCESS_TEXT};
                        "></span>
                        Bước 1/3
                    </span>
                ''')

            # Main address card
            with ui.element('div').classes(
                f'w-full bg-white rounded-[14px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as card:
                card.__enter__()
                card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                with ui.column().classes('w-full p-5 sm:p-6 gap-5'):

                    # Section header
                    with ui.row().classes('w-full items-start justify-between flex-wrap gap-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('Select Delivery Address').classes(
                                f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                            )
                            ui.label('Chọn vị trí tiếp nhận đơn hàng tại khu vực TP. Hồ Chí Minh').classes(
                                f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                            )
                        ui.link('Thêm địa chỉ mới', target='#').classes(
                            f'text-[{Theme.PRIMARY}] font-semibold hover:underline text-sm'
                        ).on('click', lambda: self.on_add_new() if self.on_add_new else None)

                    # Selected address card
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.PRIMARY_SOFT}] border border-[{Theme.PRIMARY_BORDER}]'
                    ):
                        with ui.row().classes('w-full items-start gap-3'):
                            # Radio dot
                            ui.html(f'''
                                <div style="
                                    width: 16px;
                                    height: 16px;
                                    border-radius: 50%;
                                    border: 4px solid {Theme.PRIMARY};
                                    background: white;
                                    flex-shrink: 0;
                                    margin-top: 2px;
                                "></div>
                            ''')
                            with ui.column().classes('flex-1 gap-1'):
                                with ui.row().classes('items-center flex-wrap gap-2'):
                                    ui.label('123 Nguyễn Huệ, District 1').classes(
                                        f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                                    )
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            padding: 2px 8px;
                                            background: {Theme.MUTED_BG};
                                            border: 1px solid {Theme.BORDER_LIGHT};
                                            border-radius: 999px;
                                            color: {Theme.TEXT_SECONDARY};
                                            font-size: 10px;
                                            font-weight: 700;
                                        ">HOME</span>
                                    ''')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            gap: 2px;
                                            padding: 2px 8px;
                                            background: {Theme.SUCCESS_BG};
                                            border: 1px solid {Theme.SUCCESS_BORDER};
                                            border-radius: 999px;
                                            color: {Theme.SUCCESS_TEXT};
                                            font-size: 10px;
                                            font-weight: 700;
                                        ">★ DEFAULT</span>
                                    ''')
                                ui.label('Cách Hub Quận 1: <strong>1.2km</strong> &bull; Dự kiến giao: <strong>15–20 phút</strong>').classes(
                                    f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                                )
                        ui.html(f'''
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                gap: 4px;
                                padding: 4px 10px;
                                background: {Theme.WARNING_BG};
                                border: 1px solid {Theme.WARNING_BG};
                                border-radius: 999px;
                                color: {Theme.WARNING_TEXT};
                                font-size: 10px;
                                font-weight: 800;
                                text-transform: uppercase;
                                letter-spacing: 0.04em;
                            ">★ Tuyến giao nhanh</span>
                        ''')

                    # Other address option
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('w-full items-center justify-between gap-3'):
                            with ui.column().classes('gap-1'):
                                ui.html('Tòa nhà Bitexco, 2 Hải Triều, Bến Nghé, Q.1 <span style="font-size: 10px; font-weight: 700; color: var(--text-secondary); margin-left: 4px;">OFFICE</span>')
                                ui.label('Cách Hub Quận 1: 0.8km').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                            ui.link('Sửa', target='#').classes(f'{Theme.TEXT_BODY_SM} font-medium text-[{Theme.TEXT_MUTED}] hover:text-[{Theme.PRIMARY}]')

                    # Hub status strip
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.INFO_BG}] border border-[#c5def7]'
                    ):
                        with ui.row().classes('w-full items-center justify-between flex-wrap gap-3'):
                            with ui.row().classes('items-center gap-3'):
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        justify-content: center;
                                        padding: 6px 8px;
                                        background: {Theme.INFO};
                                        color: white;
                                        border-radius: 6px;
                                        font-size: 10px;
                                        font-weight: 800;
                                    ">HUB</span>
                                ''')
                                with ui.column().classes('gap-0.5'):
                                    ui.label('Đơn hàng được chuẩn bị tại Bếp Trung Tâm SaigonBite #01').classes(
                                        f'{Theme.TEXT_BODY} font-extrabold text-[#0c589c]'
                                    )
                                    ui.label('68 Lê Lợi, Phường Bến Nghé, Quận 1 &bull; Tiêu chuẩn nhiệt nóng 100%').classes(
                                        f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                                    )
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    gap: 4px;
                                    padding: 4px 10px;
                                    background: {Theme.SUCCESS_BG};
                                    border: 1px solid {Theme.SUCCESS_BORDER};
                                    border-radius: 999px;
                                    color: {Theme.SUCCESS_TEXT};
                                    font-size: 11px;
                                    font-weight: 700;
                                ">● Đang phục vụ</span>
                            ''')

                    # Continue button
                    ui.button('CONTINUE TO PRICING', on_click=lambda: self.on_continue() if self.on_continue else None, icon='arrow_forward').classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 13px; padding-bottom: 13px;')

                    ui.label('Bảo mật đơn hàng với hệ thống giao thực phẩm đạt chuẩn an toàn').classes(
                        f'text-center {Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]'
                    )

                card.__exit__(None, None, None)

            # Guarantees grid
            with ui.row().classes('w-full gap-3 mt-6'):
                guarantees = [
                    {'icon': '45°C', 'color': 'warning', 'title': 'Đóng gói giữ nhiệt', 'desc': 'Túi nhôm bảo quản 45°C'},
                    {'icon': 'SLA', 'color': 'info', 'title': 'Cam kết đúng giờ', 'desc': 'Trễ > 15p hoàn tiền 20%'},
                    {'icon': 'GPS', 'color': 'success', 'title': 'Theo dõi Realtime', 'desc': 'Cập nhật GPS từng chặng'},
                ]
                for g in guarantees:
                    color_map = {
                        'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT),
                        'info': (Theme.INFO_BG, Theme.INFO_TEXT),
                        'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT),
                    }
                    bg, text = color_map[g['color']]
                    with ui.element('div').classes(
                        f'flex-1 p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('items-start gap-3'):
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    justify-content: center;
                                    padding: 5px 7px;
                                    background: {bg};
                                    border: 1px solid {bg};
                                    border-radius: 6px;
                                    color: {text};
                                    font-size: 10px;
                                    font-weight: 800;
                                ">{g['icon']}</span>
                            ''')
                            with ui.column().classes('gap-0.5'):
                                ui.label(g['title']).classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label(g['desc']).classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}]')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class OrderPricingSummaryScreen:
    """
    Order Pricing Summary Screen component matching figma/screens/order-pricing-summary.html

    Features:
    - 1160px max-width checkout container
    - Step indicator (STEP 02 OF 03)
    - Two-column layout (1.55fr / 1fr) responsive at 880px
    - Left: Ticket card with 4px top border, dish rows with orange qty badges
    - Right: Summary card with pricing lines, voucher input, grand total
    - Kitchen hero banner with gradient background
    - Delivery address card with edit link
    """

    def __init__(
        self,
        on_continue: Callable = None,
        on_edit_address: Callable = None,
        on_apply_voucher: Callable = None,
        classes: str = '',
    ):
        self.on_continue = on_continue
        self.on_edit_address = on_edit_address
        self.on_apply_voucher = on_apply_voucher
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Navbar
        with ui.header().classes('w-full bg-white border-b border-[#e2e6ee] px-4 sm:px-6 py-3'):
            with ui.row().classes('w-full max-w-[1160px] mx-auto items-center justify-between'):
                ui.html(f'''
                    <a href="#" class="flex items-center gap-2">
                        <span style="
                            width: 32px;
                            height: 32px;
                            border-radius: 8px;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            font-weight: 800;
                            font-size: 14px;
                        ">SB</span>
                        <span style="font-weight: 800; font-size: 18px; color: {Theme.TEXT_PRIMARY};">SaigonBite</span>
                    </a>
                ''')
                with ui.row().classes('items-center gap-4 hidden md:flex'):
                    for label, active in [('Checkout', True), ('Addresses', False), ('Payments', False), ('Order Status', False)]:
                        ui.link(label, target='#').classes(
                            f'{Theme.TEXT_BODY_SM} font-medium '
                            f'{"text-[{Theme.PRIMARY}]" if active else "text-[{Theme.TEXT_SECONDARY}] hover:text-[{Theme.PRIMARY}]"}'
                        )
                ui.html(f'''
                    <a href="#" title="Account" style="
                        width: 40px;
                        height: 40px;
                        border-radius: 50%;
                        background: {Theme.MUTED_BG};
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        color: {Theme.TEXT_SECONDARY};
                    ">👤</a>
                ''')

        # Checkout container - 1160px max-width
        with ui.column().classes('w-full max-w-[1160px] mx-auto px-4 sm:px-5 py-6'):

            # Step top row
            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 mb-4'):
                with ui.column().classes('gap-1'):
                    ui.html(f'''
                        <div style="
                            display: inline-flex;
                            align-items: center;
                            gap: 6px;
                            font-size: 11px;
                            font-weight: 800;
                            color: {Theme.PRIMARY};
                            letter-spacing: 0.05em;
                            text-transform: uppercase;
                        ">
                            <span style="
                                width: 6px;
                                height: 6px;
                                border-radius: 50%;
                                background: {Theme.PRIMARY};
                            "></span>
                            STEP 02 OF 03 &bull; Báo giá &amp; Chi phí đơn hàng
                        </div>
                    ''')
                    ui.label('Place an Order').classes(f'{Theme.TEXT_H3} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                ui.html(f'''
                    <span style="
                        display: inline-flex;
                        align-items: center;
                        gap: 4px;
                        padding: 4px 10px;
                        background: {Theme.SUCCESS_BG};
                        border: 1px solid {Theme.SUCCESS_BORDER};
                        border-radius: 999px;
                        color: {Theme.SUCCESS_TEXT};
                        font-size: 11px;
                        font-weight: 700;
                    ">
                        <span style="
                            width: 6px;
                            height: 6px;
                            border-radius: 50%;
                            background: {Theme.SUCCESS_TEXT};
                        "></span>
                        Saigon District 1 Hub &bull; Direct Dispatch Line
                    </span>
                ''')

            # Two column checkout
            with ui.row().classes('w-full gap-5 flex-wrap'):
                # Left column - Ticket card (1.55fr)
                with ui.column().classes('flex-1 min-w-[320px] gap-4'):
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
                    ) as card:
                        card.__enter__()
                        card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                        with ui.column().classes('w-full p-5 gap-4'):

                            # Ticket header
                            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 pb-4 border-b border-[#e2e6ee]'):
                                with ui.row().classes('items-center flex-wrap gap-2'):
                                    ui.label('TK-#8942').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            padding: 2px 8px;
                                            background: {Theme.INFO_BG};
                                            border: 1px solid #c5def7;
                                            border-radius: 999px;
                                            color: {Theme.INFO_TEXT};
                                            font-size: 10px;
                                            font-weight: 800;
                                            text-transform: uppercase;
                                        ">EXPRESS DELIVERY</span>
                                    ''')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 4px 10px;
                                        background: {Theme.WARNING_BG};
                                        border: 1px solid {Theme.WARNING_BG};
                                        border-radius: 999px;
                                        color: {Theme.WARNING_TEXT};
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">Est. Cook &amp; Pack: 14 mins</span>
                                ''')

                            # Dish rows
                            dishes = [
                                {'qty': '1x', 'name': 'Phở Bò Đặc Biệt Saigon', 'mods': ['+ Bánh phở tươi, tái nạm gầu giòn', '+ Hành trần béo, quẩy giòn thơm'], 'price': '95,000 VND'},
                                {'qty': '2x', 'name': 'Gỏi Cuốn Tôm Thịt &amp; Nước Chấm Tương', 'mods': ['+ Không rau mùi tàu, tương đậu phộng rang'], 'price': '80,000 VND'},
                            ]
                            for dish in dishes:
                                with ui.element('div').classes(
                                    f'w-full p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                                ):
                                    with ui.row().classes('w-full items-start justify-between gap-3'):
                                        with ui.row().classes('items-start gap-3 flex-1'):
                                            ui.html(f'''
                                                <span style="
                                                    width: 28px;
                                                    height: 28px;
                                                    border-radius: 6px;
                                                    background: {Theme.PRIMARY};
                                                    color: white;
                                                    display: inline-flex;
                                                    align-items: center;
                                                    justify-content: center;
                                                    font-size: 12px;
                                                    font-weight: 800;
                                                    flex-shrink: 0;
                                                ">{dish['qty']}</span>
                                            ''')
                                            with ui.column().classes('gap-1'):
                                                ui.label(dish['name']).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                                for mod in dish['mods']:
                                                    ui.label(mod).classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_SECONDARY}]')
                                        ui.label(dish['price']).classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            # Meta 2 cards
                            with ui.row().classes('w-full gap-3'):
                                # Optimal courier route
                                with ui.element('div').classes(
                                    f'flex-1 p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                                ):
                                    with ui.row().classes('items-center gap-3'):
                                        ui.html(f'''
                                            <div style="
                                                width: 36px;
                                                height: 36px;
                                                border-radius: 6px;
                                                background: {Theme.INFO_BG};
                                                color: {Theme.INFO_TEXT};
                                                display: inline-flex;
                                                align-items: center;
                                                justify-content: center;
                                                font-weight: 800;
                                                font-size: 13px;
                                                flex-shrink: 0;
                                            ">A</div>
                                        ''')
                                        with ui.column().classes('gap-0.5'):
                                            ui.label('OPTIMAL COURIER ROUTE').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                                            ui.html('4.5 km &bull; <span style="font-weight: 600; color: var(--text-secondary);">~18 mins dispatch</span>').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} font-extrabold')

                                # Expedite hub
                                with ui.element('div').classes(
                                    f'flex-1 p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                                ):
                                    with ui.row().classes('items-center gap-3'):
                                        ui.html(f'''
                                            <div style="
                                                width: 36px;
                                                height: 36px;
                                                border-radius: 6px;
                                                background: {Theme.SUCCESS_BG};
                                                color: {Theme.SUCCESS_TEXT};
                                                display: inline-flex;
                                                align-items: center;
                                                justify-content: center;
                                                font-weight: 800;
                                                font-size: 13px;
                                                flex-shrink: 0;
                                            ">HUB</div>
                                        ''')
                                        with ui.column().classes('gap-0.5'):
                                            ui.label('EXPEDITE HUB').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                                            ui.html('&bull; AVAILABLE').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.SUCCESS_TEXT}]')

                            # Kitchen hero banner
                            with ui.element('div').classes(
                                f'w-full rounded-[10px] p-5 min-h-[128px] flex flex-col justify-end relative overflow-hidden'
                            ) as banner:
                                banner.__enter__()
                                banner.style(f'''
                                    background: linear-gradient(120deg, #1e2430 0%, #3b2618 55%, #6b3410 100%);
                                    color: white;
                                ''')
                                ui.label('HANDCRAFTED STANDARD').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style('color: #fdba74;')
                                ui.label('Direct from Saigon Culinary Hub #04').classes(f'{Theme.TEXT_H5} font-extrabold').style('margin-top: 3px;')
                                ui.label('Prepped freshly upon kitchen ticket bump.').classes(f'{Theme.TEXT_BODY_SM}').style('color: #e5e7eb; margin-top: 2px;')
                                banner.__exit__(None, None, None)

                        card.__exit__(None, None, None)

                # Right column - Summary card (1fr)
                with ui.column().classes('w-full min-w-[320px] gap-4'):
                    # Summary card
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
                    ) as card:
                        card.__enter__()
                        card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                        with ui.column().classes('w-full p-5 gap-4'):

                            # Summary header
                            with ui.row().classes('w-full items-start justify-between gap-3 mb-3'):
                                with ui.column().classes('gap-0.5'):
                                    ui.label('Pricing Summary').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('Review fees, kitchen hub rates and discounts').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 8px;
                                        background: {Theme.MUTED_BG};
                                        border: 1px solid {Theme.BORDER_LIGHT};
                                        border-radius: 999px;
                                        color: {Theme.TEXT_SECONDARY};
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">VND currency</span>
                                ''')

                            # Line items
                            line_items = [
                                ('Hub status:', ui.html(f'<span class="badge badge-success">● AVAILABLE</span>')),
                                ('Distance:', ui.label('4.5 km').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold')),
                                ('Food subtotal:', ui.label('175,000 VND').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold')),
                                ('Delivery fee:', ui.label('37,500 VND').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold')),
                            ]
                            for label_text, value_elem in line_items:
                                with ui.row().classes('w-full items-center justify-between py-1'):
                                    ui.label(label_text).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                                    value_elem

                            # Voucher row
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[6px] '
                                f'bg-[{Theme.SUCCESS_BG}] border border-[{Theme.SUCCESS_BORDER}]'
                            ):
                                with ui.row().classes('w-full items-center justify-between'):
                                    ui.html(f'<span style="display: inline-flex; align-items: center; gap: 4px; font-size: 12.5px; font-weight: 700; color: {Theme.SUCCESS_TEXT};">✓ Voucher discount:</span>')
                                    ui.label('-35,000 VND').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.SUCCESS_TEXT}]')

                            # Voucher input
                            ui.label('Voucher code').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                            with ui.row().classes('w-full gap-2'):
                                voucher_input = ui.input(value='SAIGON20').classes(
                                    f'flex-1 {Theme.get_input_classes("md")} bg-[{Theme.SUBTLE_BG}] font-[{Theme.FONT_MONO}] font-extrabold text-[12.5px]'
                                ).props('dense')
                                ui.button('APPLY', on_click=lambda: self.on_apply_voucher(voucher_input.value) if self.on_apply_voucher else None).classes(
                                    f'{Theme.get_button_classes("success", "md", False)} px-4 py-2 text-sm'
                                ).style('font-size: 12px;')
                            ui.html(f'<div style="font-size: 11.5px; color: {Theme.SUCCESS_TEXT}; font-weight: 600;">Voucher <strong>SAIGON20</strong> active: 20% off subtotal capped at 35k</div>')

                            # Grand total
                            with ui.element('div').classes('w-full pt-4 border-t border-[#e2e6ee]'):
                                with ui.row().classes('w-full items-end justify-between gap-3'):
                                    with ui.column().classes('gap-0.5'):
                                        ui.label('GRAND TOTAL').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_SECONDARY}]')
                                        ui.label('Inclusive of VAT &amp; regional transit').classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}]')
                                    with ui.row().classes('items-baseline gap-1'):
                                        ui.label('177,500').classes(f'{Theme.TEXT_MONO} text-3xl font-extrabold').style(f'color: {Theme.PRIMARY};')
                                        ui.label('VND').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.PRIMARY};')

                            # Continue button
                            ui.button('CONTINUE TO PAYMENT', on_click=lambda: self.on_continue() if self.on_continue else None, icon='arrow_forward').classes(
                                f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm mt-4'
                            ).style('font-size: 13px; padding-top: 13px; padding-bottom: 13px;')

                            # Security badges
                            with ui.row().classes('w-full justify-between text-xs text-[{Theme.TEXT_MUTED}] mt-3'):
                                ui.label('256-bit Encrypted Checkout')
                                ui.label('Direct Kitchen Track')

                        card.__exit__(None, None, None)

                    # Delivery card
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.row().classes('w-full items-start justify-between gap-3'):
                            with ui.column().classes('gap-1'):
                                ui.label('Delivering to').classes(f'{Theme.TEXT_CAPTION} font-extrabold text-[{Theme.TEXT_MUTED}]')
                                ui.label('72 Le Thanh Ton, Ben Nghe Ward, District 1, HCMC').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label('Floor 12 &bull; Contact: +84 908 *** 392').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            ui.link('Edit', target='#').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.PRIMARY}] hover:underline').on('click', lambda: self.on_edit_address() if self.on_edit_address else None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class SelectDeliveryAddressScreen:
    """
    Select Delivery Address Screen component matching figma/screens/select-delivery-address.html

    Features:
    - 820px max-width page wrapper
    - Breadcrumb with step indicator
    - Main card with 4px top border
    - Selected address with orange radio dot
    - Other address options
    - Hub status strip
    - Continue button
    - 3-column guarantees grid (responsive to 1-col at 680px)
    """

    def __init__(
        self,
        on_continue: Callable = None,
        on_add_new: Callable = None,
        on_select: Callable = None,
        classes: str = '',
    ):
        self.on_continue = on_continue
        self.on_add_new = on_add_new
        self.on_select = on_select
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Navbar
        with ui.header().classes('w-full bg-white border-b border-[#e2e6ee] px-4 sm:px-6 py-3'):
            with ui.row().classes('w-full max-w-[820px] mx-auto items-center justify-between'):
                ui.html(f'''
                    <a href="#" class="flex items-center gap-2">
                        <span style="
                            width: 32px;
                            height: 32px;
                            border-radius: 8px;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center;
                            font-weight: 800;
                            font-size: 14px;
                        ">SB</span>
                        <span style="font-weight: 800; font-size: 18px; color: {Theme.TEXT_PRIMARY};">SaigonBite</span>
                    </a>
                ''')
                with ui.row().classes('items-center gap-4 hidden md:flex'):
                    for label, active in [('Checkout', True), ('Addresses', False), ('Payments', False), ('Order Status', False)]:
                        ui.link(label, target='#').classes(
                            f'{Theme.TEXT_BODY_SM} font-medium '
                            f'{"text-[{Theme.PRIMARY}]" if active else "text-[{Theme.TEXT_SECONDARY}] hover:text-[{Theme.PRIMARY}]"}'
                        )
                ui.html(f'''
                    <a href="#" title="Account" style="
                        width: 40px;
                        height: 40px;
                        border-radius: 50%;
                        background: {Theme.MUTED_BG};
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        color: {Theme.TEXT_SECONDARY};
                    ">👤</a>
                ''')

        # Page wrapper - 820px max-width
        with ui.column().classes('w-full max-w-[820px] mx-auto px-4 sm:px-5 py-6'):

            # Breadcrumb
            ui.html(f'''
                <div style="
                    font-size: 11px;
                    font-weight: 800;
                    color: {Theme.PRIMARY};
                    letter-spacing: 0.04em;
                    text-transform: uppercase;
                    margin-bottom: 6px;
                ">
                    <span style="
                        display: inline-flex;
                        align-items: center;
                        justify-content: center;
                        width: 20px;
                        height: 20px;
                        background: {Theme.DANGER};
                        color: white;
                        border-radius: 4px;
                        font-size: 10px;
                        margin-right: 4px;
                    ">1</span>
                    ĐẶT MÓN &amp; GIAO HÀNG &rsaquo; CHỌN ĐỊA CHỈ &rsaquo; TÍNH GIÁ &amp; THANH TOÁN
                </div>
            ''')

            # Page title
            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 mb-4'):
                ui.label('Place an Order').classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                ui.html(f'''
                    <span style="
                        display: inline-flex;
                        align-items: center;
                        gap: 4px;
                        padding: 4px 10px;
                        background: {Theme.SUCCESS_BG};
                        border: 1px solid {Theme.SUCCESS_BORDER};
                        border-radius: 999px;
                        color: {Theme.SUCCESS_TEXT};
                        font-size: 11px;
                        font-weight: 700;
                    ">
                        ✓ Bước 1/3
                    </span>
                ''')

            # Main address card
            with ui.element('div').classes(
                f'w-full bg-white rounded-[14px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as card:
                card.__enter__()
                card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                with ui.column().classes('w-full p-5 sm:p-6 gap-5'):

                    # Section header
                    with ui.row().classes('w-full items-start justify-between flex-wrap gap-3'):
                        with ui.column().classes('gap-1'):
                            ui.label('Select Delivery Address').classes(
                                f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                            )
                            ui.label('Chọn vị trí tiếp nhận đơn hàng tại khu vực TP. Hồ Chí Minh').classes(
                                f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                            )
                        ui.link('Thêm địa chỉ mới', target='#').classes(
                            f'text-[{Theme.PRIMARY}] font-semibold hover:underline text-sm'
                        ).on('click', lambda: self.on_add_new() if self.on_add_new else None)

                    # Selected address
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.PRIMARY_SOFT}] border border-[{Theme.PRIMARY_BORDER}]'
                    ):
                        with ui.row().classes('w-full items-start gap-3'):
                            ui.html(f'''
                                <div style="
                                    width: 16px;
                                    height: 16px;
                                    border-radius: 50%;
                                    border: 4px solid {Theme.PRIMARY};
                                    background: white;
                                    flex-shrink: 0;
                                    margin-top: 2px;
                                "></div>
                            ''')
                            with ui.column().classes('flex-1 gap-1'):
                                with ui.row().classes('items-center flex-wrap gap-2'):
                                    ui.label('123 Nguyễn Huệ, District 1').classes(
                                        f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]'
                                    )
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            padding: 2px 8px;
                                            background: {Theme.MUTED_BG};
                                            border: 1px solid {Theme.BORDER_LIGHT};
                                            border-radius: 999px;
                                            color: {Theme.TEXT_SECONDARY};
                                            font-size: 10px;
                                            font-weight: 700;
                                        ">HOME</span>
                                    ''')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            gap: 2px;
                                            padding: 2px 8px;
                                            background: {Theme.SUCCESS_BG};
                                            border: 1px solid {Theme.SUCCESS_BORDER};
                                            border-radius: 999px;
                                            color: {Theme.SUCCESS_TEXT};
                                            font-size: 10px;
                                            font-weight: 700;
                                        ">★ DEFAULT</span>
                                    ''')
                                ui.label('Cách Hub Quận 1: <strong>1.2km</strong> &bull; Dự kiến giao: <strong>15–20 phút</strong>').classes(
                                    f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                                )
                        ui.html(f'''
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                gap: 4px;
                                padding: 4px 10px;
                                background: {Theme.WARNING_BG};
                                border: 1px solid {Theme.WARNING_BG};
                                border-radius: 999px;
                                color: {Theme.WARNING_TEXT};
                                font-size: 10px;
                                font-weight: 800;
                                text-transform: uppercase;
                                letter-spacing: 0.04em;
                            ">★ Tuyến giao nhanh</span>
                        ''')

                    # Other address
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('w-full items-center justify-between gap-3'):
                            with ui.column().classes('gap-1'):
                                ui.html('Tòa nhà Bitexco, 2 Hải Triều, Bến Nghé, Q.1 <span style="font-size: 10px; font-weight: 700; color: var(--text-secondary); margin-left: 4px;">OFFICE</span>')
                                ui.label('Cách Hub Quận 1: 0.8km').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                            ui.link('Sửa', target='#').classes(f'{Theme.TEXT_BODY_SM} font-medium text-[{Theme.TEXT_MUTED}] hover:text-[{Theme.PRIMARY}]')

                    # Hub status strip
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.INFO_BG}] border border-[#c5def7]'
                    ):
                        with ui.row().classes('w-full items-center justify-between flex-wrap gap-3'):
                            with ui.row().classes('items-center gap-3'):
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        justify_content: center;
                                        padding: 6px 8px;
                                        background: {Theme.INFO};
                                        color: white;
                                        border-radius: 6px;
                                        font-size: 10px;
                                        font-weight: 800;
                                    ">HUB</span>
                                ''')
                                with ui.column().classes('gap-0.5'):
                                    ui.label('Đơn hàng được chuẩn bị tại Bếp Trung Tâm SaigonBite #01').classes(
                                        f'{Theme.TEXT_BODY} font-extrabold text-[#0c589c]'
                                    )
                                    ui.label('68 Lê Lợi, Phường Bến Nghé, Quận 1 &bull; Tiêu chuẩn nhiệt nóng 100%').classes(
                                        f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]'
                                    )
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    gap: 4px;
                                    padding: 4px 10px;
                                    background: {Theme.SUCCESS_BG};
                                    border: 1px solid {Theme.SUCCESS_BORDER};
                                    border-radius: 999px;
                                    color: {Theme.SUCCESS_TEXT};
                                    font-size: 11px;
                                    font-weight: 700;
                                ">● Đang phục vụ</span>
                            ''')

                    # Continue button
                    ui.button('CONTINUE TO PRICING', on_click=lambda: self.on_continue() if self.on_continue else None, icon='arrow_forward').classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 13px; padding-bottom: 13px;')

                    ui.label('Bảo mật đơn hàng với hệ thống giao thực phẩm đạt chuẩn an toàn').classes(
                        f'text-center {Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]'
                    )

                card.__exit__(None, None, None)

            # Guarantees grid - 3 columns, responsive to 1 at 680px
            with ui.row().classes('w-full gap-3 mt-6'):
                guarantees = [
                    {'icon': '45°C', 'color': 'warning', 'title': 'Đóng gói giữ nhiệt', 'desc': 'Túi nhôm bảo quản 45°C'},
                    {'icon': 'SLA', 'color': 'info', 'title': 'Cam kết đúng giờ', 'desc': 'Trễ > 15p hoàn tiền 20%'},
                    {'icon': 'GPS', 'color': 'success', 'title': 'Theo dõi Realtime', 'desc': 'Cập nhật GPS từng chặng'},
                ]
                for g in guarantees:
                    color_map = {
                        'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT),
                        'info': (Theme.INFO_BG, Theme.INFO_TEXT),
                        'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT),
                    }
                    bg, text = color_map[g['color']]
                    with ui.element('div').classes(
                        f'flex-1 min-w-[200px] p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('items-start gap-3'):
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    justify-content: center;
                                    padding: 5px 7px;
                                    background: {bg};
                                    border: 1px solid {bg};
                                    border-radius: 6px;
                                    color: {text};
                                    font-size: 10px;
                                    font-weight: 800;
                                ">{g['icon']}</span>
                            ''')
                            with ui.column().classes('gap-0.5'):
                                ui.label(g['title']).classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label(g['desc']).classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}]')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class SelectPaymentMethodScreen:
    """
    Select Payment Method Screen component matching figma/screens/select-payment-method.html

    Features:
    - 1140px max-width page wrapper
    - Stepper pill group (Delivery → Items → Payment)
    - Two-column layout (1.45fr / 1fr) responsive at 880px
    - Left: Payment card with COD selected (brand-soft bg, brand-border)
    - Right: Order summary side card with dish mini items, pricing, promo card
    - COD limit box, domestic gateway options with badges
    - SSL note box
    - Place order button (success)
    - Hotline support card
    """

    def __init__(
        self,
        on_place_order: Callable = None,
        on_back: Callable = None,
        classes: str = '',
    ):
        self.on_place_order = on_place_order
        self.on_back = on_back
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Navbar
        with ui.header().classes('w-full bg-white border-b border-[#e2e6ee] px-4 sm:px-6 py-3'):
            with ui.row().classes('w-full max-w-[1140px] mx-auto items-center justify-between'):
                ui.html(f'''
                    <a href="#" class="flex items-center gap-2">
                        <span style="
                            width: 32px;
                            height: 32px;
                            border-radius: 8px;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify_content: center;
                            font-weight: 800;
                            font-size: 14px;
                        ">SB</span>
                        <span style="font-weight: 800; font-size: 18px; color: {Theme.TEXT_PRIMARY};">SaigonBite</span>
                    </a>
                ''')
                with ui.row().classes('items-center gap-4 hidden md:flex'):
                    for label, active in [('Checkout', False), ('Addresses', False), ('Payments', True), ('Order Status', False)]:
                        ui.link(label, target='#').classes(
                            f'{Theme.TEXT_BODY_SM} font-medium '
                            f'{"text-[{Theme.PRIMARY}]" if active else "text-[{Theme.TEXT_SECONDARY}] hover:text-[{Theme.PRIMARY}]"}'
                        )
                ui.html(f'''
                    <a href="#" title="Account" style="
                        width: 40px;
                        height: 40px;
                        border-radius: 50%;
                        background: {Theme.MUTED_BG};
                        display: flex;
                        align-items: center;
                        justify-content: center;
                        color: {Theme.TEXT_SECONDARY};
                    ">👤</a>
                ''')

        # Page wrapper - 1140px max-width
        with ui.column().classes('w-full max-w-[1140px] mx-auto px-4 sm:px-5 py-6'):

            # Header bar
            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 mb-4'):
                with ui.column().classes('gap-1'):
                    ui.html(f'''
                        <div style="
                            font-size: 11px;
                            font-weight: 800;
                            color: {Theme.PRIMARY};
                            letter-spacing: 0.04em;
                            text-transform: uppercase;
                        ">
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                justify-content: center;
                                width: 20px;
                                height: 20px;
                                background: {Theme.WARNING};
                                color: white;
                                border-radius: 4px;
                                font-size: 10px;
                                margin-right: 4px;
                            ">COD</span>
                            BƯỚC 3 / 3 &bull; CHECKOUT FLOW
                        </div>
                    ''')
                    ui.label('Thanh toán đơn hàng').classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                # Stepper pill group
                with ui.element('div').classes(
                    f'inline-flex flex-wrap gap-2 '
                    f'bg-white border border-[{Theme.BORDER_LIGHT}] rounded-[999px] px-4 py-2'
                ):
                    steps = [
                        ('✓ Giao hàng', Theme.SUCCESS_TEXT),
                        ('•', Theme.TEXT_MUTED),
                        ('✓ Món ăn', Theme.SUCCESS_TEXT),
                        ('•', Theme.TEXT_MUTED),
                        ('● Thanh toán', Theme.PRIMARY),
                    ]
                    for text, color in steps:
                        ui.label(text).classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {color};')

            # Two column grid
            with ui.row().classes('w-full gap-5 flex-wrap'):
                # Left column - Payment methods (1.45fr)
                with ui.column().classes('flex-1 min-w-[320px] gap-4'):
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
                    ) as card:
                        card.__enter__()
                        card.style(f'border-top: 4px solid {Theme.PRIMARY};')

                        with ui.column().classes('w-full p-5 sm:p-6 gap-4'):

                            # Header
                            with ui.row().classes('w-full items-start justify-between'):
                                with ui.column().classes('gap-0.5'):
                                    ui.label('Select Payment Method').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('Chọn phương thức thanh toán an toàn và thuận tiện nhất').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 8px;
                                        background: {Theme.MUTED_BG};
                                        border: 1px solid {Theme.BORDER_LIGHT};
                                        border-radius: 999px;
                                        color: {Theme.TEXT_SECONDARY};
                                        font-size: 11px;
                                        font-weight: 700;
                                    ">✓</span>
                                ''')

                            # COD Selected
                            with ui.element('div').classes(
                                f'w-full p-4 rounded-[10px] '
                                f'bg-[{Theme.PRIMARY_SOFT}] border-2 border-[{Theme.PRIMARY_BORDER}]'
                            ):
                                with ui.row().classes('w-full items-center justify-between gap-3'):
                                    with ui.row().classes('items-center gap-3'):
                                        ui.html(f'''
                                            <div style="
                                                width: 16px;
                                                height: 16px;
                                                border-radius: 50%;
                                                border: 4px solid {Theme.PRIMARY};
                                                background: white;
                                                flex-shrink: 0.
                                            "></div>
                                        ''')
                                        with ui.column().classes('gap-0.5'):
                                            ui.label('COD').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                            ui.label('(Cash on Delivery / Tiền mặt)').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            padding: 2px 8px;
                                            background: {Theme.SUCCESS_BG};
                                            border: 1px solid {Theme.SUCCESS_BORDER};
                                            border-radius: 999px;
                                            color: {Theme.SUCCESS_TEXT};
                                            font-size: 11px;
                                            font-weight: 700.
                                        ">Khuyên dùng</span>
                                    ''')
                                ui.label('Thanh toán trực tiếp bằng tiền mặt khi tài xế giao món đến tận nơi.').classes(
                                    f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}] ml-6 mt-2'
                                )
                                ui.html(f'''
                                    <div style="
                                        margin-left: 24px;
                                        margin-top: 10px;
                                        padding: 8px 12px;
                                        background: white;
                                        border: 1px solid {Theme.PRIMARY_BORDER};
                                        border-radius: 6px;
                                        font-size: 12px;
                                        color: {Theme.TEXT_SECONDARY};
                                    ">
                                        Hạn mức COD tối đa: <strong>2.000.000đ</strong>. Kiểm tra món trước khi nhận.
                                    </div>
                                ''')

                            # Domestic Gateway (unselected)
                            with ui.element('div').classes(
                                f'w-full p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                            ):
                                with ui.row().classes('items-center flex-wrap gap-3'):
                                    ui.html(f'''
                                        <div style="
                                            width: 14px;
                                            height: 14px;
                                            border-radius: 50%;
                                            border: 1.8px solid {Theme.BORDER_MEDIUM};
                                            flex-shrink: 0.
                                        "></div>
                                    ''')
                                    ui.label('DOMESTIC_GATEWAY').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                                    with ui.row().classes('gap-2'):
                                        for badge_text, badge_color in [('VNPay', 'info'), ('MoMo', 'danger'), ('ATM / QR', 'neutral')]:
                                            color_map = {
                                                'info': (Theme.INFO_BG, Theme.INFO_TEXT),
                                                'danger': (Theme.DANGER_BG, Theme.DANGER_TEXT),
                                                'neutral': (Theme.MUTED_BG, Theme.TEXT_SECONDARY),
                                            }
                                            bg, text = color_map[badge_color]
                                            ui.html(f'''
                                                <span style="
                                                    display: inline-flex;
                                                    align-items: center;
                                                    padding: 2px 8px;
                                                    background: {bg};
                                                    border: 1px solid {bg};
                                                    border-radius: 999px;
                                                    color: {text};
                                                    font-size: 10px;
                                                    font-weight: 700.
                                                ">{badge_text}</span>
                                            ''')
                                ui.label('Thanh toán không tiền mặt bảo mật qua mã VNPAY-QR, Thẻ ATM 42 ngân hàng nội địa hoặc Ví MoMo.').classes(
                                    f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}] ml-6 mt-2'
                                )
                                ui.html(f'''
                                    <div style="
                                        margin-left: 22px;
                                        margin-top: 10px;
                                        padding: 8px 12px.
                                        background: {Theme.SUBTLE_BG}.
                                        border: 1px solid {Theme.BORDER_LIGHT}.
                                        border-radius: 6px.
                                        font-size: 11.5px.
                                        color: {Theme.TEXT_SECONDARY}.
                                    ">
                                        Bảo mật mã hóa 256-bit chuẩn PCI DSS cấp 1 quốc tế.
                                    </div>
                                ''')

                            # Certification row
                            with ui.row().classes('w-full items-center justify-between py-2 text-sm text-[{Theme.TEXT_SECONDARY}]'):
                                ui.label('Được chứng nhận bởi Ngân hàng Nhà nước Việt Nam')
                                ui.label('Giao dịch 100% bảo vệ').classes(f'font-extrabold').style(f'color: {Theme.SUCCESS_TEXT};')

                            # Place order button
                            ui.button('PLACE ORDER (XÁC NHẬN ĐẶT HÀNG)', on_click=lambda: self.on_place_order() if self.on_place_order else None, icon='check').classes(
                                f'w-full {Theme.get_button_classes("success", "md", True)} py-3 text-sm'
                            ).style('font-size: 13px; padding-top: 13px; padding-bottom: 13px;')

                            # Promo card
                            with ui.element('div').classes(
                                f'w-full p-4 rounded-[10px] '
                                f'bg-[{Theme.INFO_BG}] border border-[#c5def7]'
                            ):
                                with ui.row().classes('items-center gap-3'):
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            justify-content: center;
                                            padding: 7px 9px.
                                            background: {Theme.INFO}.
                                            color: white.
                                            border-radius: 6px.
                                            font-size: 11px.
                                            font-weight: 800.
                                        ">25m</span>
                                    ''')
                                    with ui.column().classes('gap-0.5'):
                                        ui.label('Cam kết giao nóng hổi trong 25 phút').classes(f'{Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.INFO_TEXT};')
                                        ui.label('Tài xế chuyên nghiệp của SaigonBite sử dụng túi giữ nhiệt chuyên dụng.').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                        card.__exit__(None, None, None)

                # Right column - Order summary (1fr)
                with ui.column().classes('w-full min-w-[320px] gap-4'):
                    # Order summary card
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-5'
                    ):
                        with ui.column().classes('w-full gap-3'):

                            # Header
                            with ui.row().classes('w-full items-center justify-between pb-3 border-b border-[#e2e6ee]'):
                                ui.label('Chi tiết đơn hàng').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 8px.
                                        background: {Theme.WARNING_BG}.
                                        border: 1px solid {Theme.WARNING_BG}.
                                        border-radius: 999px.
                                        color: {Theme.WARNING_TEXT}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">3 món</span>
                                ''')

                            # Dish mini items
                            dishes = [
                                {'icon': 'PHO', 'name': 'Phở Bò Tái Lăn Đặc Biệt', 'detail': 'x1 &bull; Thêm quẩy giòn', 'price': '85.000đ'},
                                {'icon': 'BM', 'name': 'Bánh Mì Thịt Nướng Giòn', 'detail': 'x2 &bull; Cay vừa', 'price': '70.000đ'},
                                {'icon': 'CF', 'name': 'Cà Phê Sữa Đá Sài Gòn', 'detail': 'x1 &bull; Ít ngọt', 'price': '32.000đ'},
                            ]
                            for i, dish in enumerate(dishes):
                                with ui.row().classes('w-full items-start justify-between gap-3 py-3'):
                                    if i < len(dishes) - 1:
                                        ui.html('<div class="w-full border-b border-[#eef0f4]" style="margin-top: -3px;"></div>')
                                    with ui.row().classes('items-center gap-3 flex-1'):
                                        ui.html(f'''
                                            <div style="
                                                width: 44px;
                                                height: 44px;
                                                border-radius: 6px.
                                                background: {Theme.PRIMARY_SOFT}.
                                                border: 1px solid {Theme.PRIMARY_BORDER}.
                                                color: {Theme.PRIMARY}.
                                                font-size: 10px.
                                                font-weight: 800.
                                                display: inline-flex.
                                                align-items: center.
                                                justify-content: center.
                                                flex-shrink: 0.
                                            ">{dish['icon']}</div>
                                        ''')
                                        with ui.column().classes('gap-0.5'):
                                            ui.label(dish['name']).classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                            ui.label(dish['detail']).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                                    ui.label(dish['price']).classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            # Pricing lines
                            pricing = [
                                ('Tạm tính', '187.000đ', Theme.TEXT_SECONDARY),
                                ('Phí vận chuyển (2.4 km)', '15.000đ', Theme.TEXT_SECONDARY),
                                ('Mã giảm giá (FREESHIP)', '-15.000đ', Theme.SUCCESS_TEXT),
                            ]
                            for label_text, value_text, color in pricing:
                                with ui.row().classes('w-full items-center justify-between py-1'):
                                    ui.label(label_text).classes(f'{Theme.TEXT_BODY_SM}').style(f'color: {color};')
                                    ui.label(value_text).classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY} font-extrabold').style(f'color: {color};')

                            # Grand total
                            with ui.element('div').classes('w-full pt-3 border-t border-[#e2e6ee]'):
                                with ui.row().classes('w-full items-end justify-between gap-3'):
                                    with ui.column().classes('gap-0.5'):
                                        ui.label('TỔNG THANH TOÁN').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                                        ui.label('187.000đ').classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold').style(f'color: {Theme.PRIMARY};')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center;
                                            padding: 2px 8px.
                                            background: {Theme.SUCCESS_BG}.
                                            border: 1px solid {Theme.SUCCESS_BORDER}.
                                            border-radius: 999px.
                                            color: {Theme.SUCCESS_TEXT}.
                                            font-size: 11px.
                                            font-weight: 700.
                                        ">Đã bao gồm VAT</span>
                                    ''')

                            # Address
                            ui.html(f'''
                                <div style="
                                    margin-top: 12px;
                                    padding-top: 10px;
                                    border-top: 1px solid {Theme.MUTED_BG};
                                    font-size: 12px;
                                    color: {Theme.TEXT_SECONDARY};
                                ">
                                    Số 45 Lê Lợi, Phường Bến Nghé, Quận 1, TP. Hồ Chí Minh
                                </div>
                            ''')

                        # End of order summary card

                    # Support card
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[14px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.row().classes('w-full items-center justify-between'):
                            with ui.column().classes('gap-0.5'):
                                ui.label('Cần hỗ trợ đặt hàng?').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                                ui.label('Hotline 1900 6868 (24/7)').classes(f'{Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.INFO_TEXT};')
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    padding: 4px 10px.
                                    background: {Theme.INFO_BG}.
                                    border: 1px solid #c5def7.
                                    border-radius: 999px.
                                    color: {Theme.INFO_TEXT}.
                                    font-size: 10px.
                                    font-weight: 800.
                                    text-transform: uppercase.
                                ">TEL</span>
                            ''')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class ShipperConfirmPickupScreen:
    """
    Shipper Confirm Pickup Screen component matching figma/screens/uc10-confirm-pickup.html

    Features:
    - 430px max-width mobile shell
    - App bar with back button, title, avatar
    - Hub badges row
    - Rack summary card with rack box (A1), order info, slot badge
    - Scanner viewport with dark background, scan frame, laser animation
    - Scanned result card with QR code
    - Matched banner (success)
    - Two-column meta boxes (Tamper Seal, Locker Lock)
    - Accept & Scan QR Pickup button (primary)
    - Report issue link
    """

    def __init__(
        self,
        on_accept: Callable = None,
        on_report_issue: Callable = None,
        on_back: Callable = None,
        classes: str = '',
    ):
        self.on_accept = on_accept
        self.on_report_issue = on_report_issue
        self.on_back = on_back
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Mobile shell - 430px max-width
        with ui.column().classes('w-full max-w-[430px] mx-auto my-4 sm:my-8'):
            with ui.element('div').classes(
                f'w-full bg-white rounded-[18px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as shell:
                shell.__enter__()

                # App bar
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee]'):
                    with ui.row().classes('items-center gap-3'):
                        ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props('flat round dense').classes(
                            f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]'
                        )
                        ui.label('Order Pickup Details').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.html(f'''
                        <div style="
                            width: 32px;
                            height: 32px;
                            border-radius: 50%;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center.
                        ">👤</div>
                    ''')

                # Mobile body
                with ui.column().classes('w-full p-4 gap-3'):

                    # Hub badges row
                    with ui.row().classes('w-full items-center justify-between flex-wrap gap-2'):
                        ui.html(f'''
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                padding: 4px 10px.
                                background: {Theme.INFO_BG}.
                                border: 1px solid #c5def7.
                                border-radius: 999px.
                                color: {Theme.INFO_TEXT}.
                                font-size: 11px.
                                font-weight: 700.
                            ">DISTRICT 1 HUB (HUB-001)</span>
                        ''')
                        ui.html(f'''
                            <span style="
                                display: inline-flex;
                                align-items: center;
                                gap: 4px.
                                padding: 4px 10px.
                                background: {Theme.SUCCESS_BG}.
                                border: 1px solid {Theme.SUCCESS_BORDER}.
                                border-radius: 999px.
                                color: {Theme.SUCCESS_TEXT}.
                                font-size: 11px.
                                font-weight: 700.
                            ">
                                <span style="
                                    width: 6px;
                                    height: 6px.
                                    border-radius: 50%.
                                    background: {Theme.SUCCESS_TEXT}.
                                "></span>
                                Bay 04 Active
                            </span>
                        ''')

                    # Rack summary card
                    with ui.element('div').classes(
                        f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('w-full items-center justify-between gap-3'):
                            with ui.row().classes('items-center gap-3'):
                                # Rack box
                                ui.html(f'''
                                    <div style="
                                        min-width: 64px;
                                        text-align: center;
                                        padding: 8px 10px.
                                        background: {Theme.PRIMARY_SOFT}.
                                        border: 1px solid {Theme.PRIMARY_BORDER}.
                                        border-radius: 6px.
                                    ">
                                        <div style="font-size: 9px; font-weight: 800; letter-spacing: 0.04em;">RACK</div>
                                        <div style="font-size: 16px; font-weight: 800; font-family: {Theme.FONT_MONO}; line-height: 1.1;">A1</div>
                                    </div>
                                ''')
                                with ui.column().classes('gap-0.5'):
                                    with ui.row().classes('items-center gap-2'):
                                        ui.label('#ORD-0001').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                        ui.html(f'''
                                            <span style="
                                                display: inline-flex;
                                                align-items: center.
                                                gap: 2px.
                                                padding: 2px 6px.
                                                background: {Theme.SUCCESS_BG}.
                                                border: 1px solid {Theme.SUCCESS_BORDER}.
                                                border-radius: 999px.
                                                color: {Theme.SUCCESS_TEXT}.
                                                font-size: 10px.
                                                font-weight: 700.
                                            ">✓</span>
                                        ''')
                                    ui.label('Saigon Central Kitchen &bull; <strong>2 sealed bags</strong>').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            # Slot badge column
                            with ui.column().classes('items-end gap-1'):
                                ui.html(f'''
                                    <span style="
                                        display: inline-block;
                                        padding: 3px 7px.
                                        background: {Theme.MUTED_BG}.
                                        color: {Theme.TEXT_PRIMARY}.
                                        font-size: 10px.
                                        font-weight: 800.
                                        border-radius: 4px.
                                    ">SLOT 08</span>
                                ''')
                                ui.label('Ready for Scan').classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.SUCCESS_TEXT};')

                    # Scanner viewport
                    with ui.element('div').classes(
                        f'w-full rounded-[10px] p-5 min-h-[220px] flex flex-col items-center justify-center relative'
                    ) as scanner:
                        scanner.__enter__()
                        scanner.style('background: #111827; color: white;')

                        # Scanner top
                        with ui.row().classes('w-full items-center justify-between absolute top-3 left-3 right-3'):
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center.
                                    gap: 6px.
                                    background: rgba(17, 24, 39, 0.85).
                                    border: 1px solid rgba(255, 255, 255, 0.2).
                                    padding: 4px 9px.
                                    border-radius: 999px.
                                    font-size: 10px.
                                    font-weight: 800.
                                ">
                                    <span style="
                                        width: 6px;
                                        height: 6px.
                                        border-radius: 50%.
                                        background: #ef4444.
                                    "></span>
                                    CAM ACTIVE
                                </span>
                            ''')
                            ui.html(f'''
                                <span style="
                                    font-size: 11px.
                                    background: rgba(255,255,255,0.12).
                                    padding: 4px 8px.
                                    border-radius: 6px.
                                ">Flash &bull; Keypad</span>
                            ''')

                        # Scanner frame
                        with ui.element('div').classes(
                            f'relative w-[150px] h-[150px] border-2 border-dashed border-white/45 rounded-[10px] flex items-center justify-center'
                        ):
                            ui.html(f'''
                                <div style="
                                    position: absolute;
                                    left: -12px;
                                    right: -12px;
                                    top: 50%;
                                    height: 2px;
                                    background: linear-gradient(90deg, transparent, #f97316, transparent);
                                    box-shadow: 0 0 8px #f97316;
                                "></div>
                            ''')
                            ui.html(f'''
                                <div style="
                                    display: grid;
                                    grid-template-columns: repeat(3, 18px);
                                    gap: 6px;
                                    padding: 12px;
                                    background: rgba(255,255,255,0.12);
                                    border-radius: 8px;
                                ">
                                    <span style="width: 18px; height: 18px; border: 3px solid white; border-radius: 3px;"></span>
                                    <span style="width: 18px; height: 18px; border: 3px solid white; border-radius: 3px;"></span>
                                    <span style="width: 18px; height: 18px; background: white; border-radius: 2px;"></span>
                                    <span style="width: 18px; height: 18px; border: 3px solid white; border-radius: 3px;"></span>
                                    <span style="width: 18px; height: 18px; background: white; border-radius: 2px;"></span>
                                    <span style="width: 18px; height: 18px; background: white; border-radius: 2px;"></span>
                                </div>
                            ''')

                        ui.html(f'''
                            <div style="
                                margin-top: 12px;
                                background: rgba(15, 23, 42, 0.85);
                                padding: 5px 12px;
                                border-radius: 999px;
                                font-size: 11px;
                                color: #e5e7eb;
                            ">Point camera at pickup rack QR code</div>
                        ''')

                        scanner.__exit__(None, None, None)

                    # Scanned result
                    with ui.column().classes('w-full gap-2'):
                        with ui.row().classes('w-full items-center justify-between'):
                            ui.label('SCANNED RACK QR CODE').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                            ui.html(f'<span style="font-size: 11px; font-weight: 700; color: {Theme.SUCCESS_TEXT};">✓ Optical Check Passed</span>')

                        with ui.element('div').classes(
                            f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                        ):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('QR-HUB-001-ORD0001-RACK-A1').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}] truncate')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        gap: 2px.
                                        padding: 4px 7px.
                                        background: {Theme.SUCCESS_BG}.
                                        border: 1px solid {Theme.SUCCESS_BORDER}.
                                        border-radius: 999px.
                                        color: {Theme.SUCCESS_TEXT}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">✓</span>
                                ''')

                    # Matched banner
                    with ui.element('div').classes(
                        f'w-full p-3 rounded-[10px] '
                        f'bg-[{Theme.SUCCESS_BG}] border border-[{Theme.SUCCESS_BORDER}]'
                    ):
                        with ui.row().classes('items-start gap-3'):
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center.
                                    justify-content: center.
                                    padding: 4px 7px.
                                    background: {Theme.SUCCESS}.
                                    color: white.
                                    border-radius: 999px.
                                    font-size: 11px.
                                    font-weight: 700.
                                ">✓</span>
                            ''')
                            with ui.column().classes('gap-1'):
                                ui.label('Matched Hub Rack A1').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label('Verified 2 bags sealed &amp; temperature controlled by Staff #502').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')

                    # Two column meta
                    with ui.row().classes('w-full gap-3'):
                        meta_items = [
                            ('Tamper Seal', '#TK-8841-OK'),
                            ('Locker Lock', 'Auto-Release'),
                        ]
                        for label, value in meta_items:
                            with ui.element('div').classes(
                                f'flex-1 p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                            ):
                                ui.label(label).classes(f'{Theme.TEXT_CAPTION} font-extrabold text-[{Theme.TEXT_MUTED}]')
                                ui.label(value).classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                    # Accept button
                    ui.button('ACCEPT &amp; SCAN QR PICKUP', on_click=lambda: self.on_accept() if self.on_accept else None, icon='check').classes(
                        f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                    ).style('font-size: 13px; padding-top: 13px; padding-bottom: 13px;')

                    # Report issue link
                    ui.html(f'''
                        <div style="text-align: center; padding-top: 4px;">
                            <a href="#" style="
                                font-size: 12px;
                                font-weight: 600;
                                color: {Theme.TEXT_SECONDARY};
                                text-decoration: none;
                            ">(?) Report Issue / Cannot Scan QR</a>
                        </div>
                    ''')

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class ShipperInTransitScreen:
    """
    Shipper In Transit Screen component matching figma/screens/uc10-in-transit.html

    Features:
    - 430px max-width mobile shell with bg-page background
    - Transit header with back button, status badge, avatar
    - Card block with order status, ETA, customer info, call button
    - COD callout with brand-soft bg, brand-border, large amount
    - Items mini card with station tag
    - Drop-off verification card with OTP, COD collected, photo
    - Confirm Drop-off button (success)
    - Exception card (danger) with failure reason, log attempt button, emergency dispatch
    """

    def __init__(
        self,
        on_confirm_dropoff: Callable = None,
        on_log_attempt: Callable = None,
        on_emergency: Callable = None,
        on_back: Callable = None,
        classes: str = '',
    ):
        self.on_confirm_dropoff = on_confirm_dropoff
        self.on_log_attempt = on_log_attempt
        self.on_emergency = on_emergency
        self.on_back = on_back
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Mobile shell - 430px max-width
        with ui.column().classes('w-full max-w-[430px] mx-auto my-4 sm:my-8'):
            with ui.element('div').classes(
                f'w-full rounded-[18px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as shell:
                shell.__enter__()
                shell.style(f'background: {Theme.BACKGROUND};')

                # Transit header
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee] bg-white'):
                    with ui.row().classes('items-center gap-3'):
                        ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props('flat round dense').classes(
                            f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]'
                        )
                        with ui.column().classes('gap-0'):
                            ui.label('In Transit — Order #ORD-0001').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            ui.label('● DELIVERY IN PROGRESS').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.SUCCESS_TEXT};')
                    ui.html(f'''
                        <div style="
                            width: 32px;
                            height: 32px;
                            border-radius: 50%;
                            background: {Theme.PRIMARY};
                            color: white;
                            display: flex;
                            align-items: center;
                            justify-content: center.
                        ">👤</div>
                    ''')

                # Transit body
                with ui.column().classes('w-full p-4 gap-3'):

                    # Card block - Order status
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[10px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.row().classes('w-full items-center justify-between'):
                            with ui.row().classes('items-center gap-2'):
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        padding: 2px 8px.
                                        background: {Theme.INFO_BG}.
                                        border: 1px solid #c5def7.
                                        border-radius: 999px.
                                        color: {Theme.INFO_TEXT}.
                                        font-size: 10px.
                                        font-weight: 800.
                                        text-transform: uppercase.
                                    ">IN TRANSIT</span>
                                ''')
                                ui.label('Order #ORD-0001').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center.
                                    gap: 4px.
                                    font-size: 12px.
                                    font-weight: 800.
                                    color: {Theme.PRIMARY}.
                                ">
                                    <span style="
                                        width: 0;
                                        height: 0.
                                        border-left: 5px solid transparent.
                                        border-right: 5px solid transparent.
                                        border-bottom: 9px solid {Theme.PRIMARY}.
                                    "></span>
                                    Est. 4 min
                                </span>
                            ''')

                        # Customer row
                        with ui.row().classes('w-full items-center justify-between gap-3 mt-3'):
                            with ui.column().classes('gap-0.5'):
                                ui.label('Nguyen Van A').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label('123 Le Loi, District 1').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                            ui.button('CALL', on_click=lambda: None).classes(
                                f'w-[40px] h-[40px] rounded-[10px] '
                                f'bg-[{Theme.PRIMARY}] text-white font-extrabold text-sm'
                            ).style('text-decoration: none;')

                    # COD callout
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.PRIMARY_SOFT}] border border-[{Theme.PRIMARY_BORDER}]'
                    ):
                        ui.label('PAYMENT REQUIRED').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.PRIMARY};')
                        ui.label('Collect COD Cash: 222,500 VND').classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}] mt-1')

                    # Items mini card
                    with ui.element('div').classes(
                        f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ):
                        with ui.row().classes('w-full items-center justify-between gap-3'):
                            with ui.row().classes('items-center gap-2'):
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        justify-content: center.
                                        padding: 3px 6px.
                                        background: {Theme.SUCCESS_BG}.
                                        border: 1px solid {Theme.SUCCESS_BORDER}.
                                        border-radius: 999px.
                                        color: {Theme.SUCCESS_TEXT}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">✓</span>
                                ''')
                                ui.label('2 items (Phở Bò, Bánh Mì) &bull; Sealed').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            ui.html(f'''
                                <div style="
                                    text-align: center;
                                    padding: 4px 8px.
                                    background: {Theme.SUBTLE_BG}.
                                    border: 1px solid {Theme.BORDER_LIGHT}.
                                    border-radius: 6px.
                                    font-size: 11px.
                                    font-weight: 700.
                                    color: {Theme.TEXT_SECONDARY}.
                                ">
                                    <div>Station</div>
                                    <div style="font-family: {Theme.FONT_MONO};">#02</div>
                                </div>
                            ''')

                    # Drop-off verification card
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[10px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.column().classes('w-full gap-3'):

                            # Header
                            with ui.row().classes('w-full items-center justify-between'):
                                with ui.row().classes('items-center gap-2'):
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center.
                                            justify-content: center.
                                            padding: 2px 6px.
                                            background: {Theme.SUCCESS_BG}.
                                            border: 1px solid {Theme.SUCCESS_BORDER}.
                                            border-radius: 999px.
                                            color: {Theme.SUCCESS_TEXT}.
                                            font-size: 11px.
                                            font-weight: 700.
                                        ">✓</span>
                                    ''')
                                    ui.label('Drop-off Verification').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.label('Step 2 of 2').classes(f'{Theme.TEXT_CAPTION} font-extrabold text-[{Theme.TEXT_MUTED}]')

                            # OTP verification
                            ui.label('Proof of Delivery (Signature / OTP)').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                with ui.row().classes('w-full items-center justify-between'):
                                    ui.label('OTP-4821').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.html(f'''
                                        <span style="
                                            display: inline-flex;
                                            align-items: center.
                                            gap: 2px.
                                            padding: 4px 8px.
                                            background: {Theme.SUCCESS_BG}.
                                            border: 1px solid {Theme.SUCCESS_BORDER}.
                                            border-radius: 999px.
                                            color: {Theme.SUCCESS_TEXT}.
                                            font-size: 11px.
                                            font-weight: 700.
                                        ">✓ VERIFIED</span>
                                    ''')

                            # COD collected
                            ui.label('COD Collected (VND)').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}] mt-3')
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_MEDIUM}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                with ui.row().classes('w-full items-center justify-between'):
                                    ui.label('₫ 222500').classes(f'{Theme.TEXT_MONO} {Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('222,500 VND').classes(f'{Theme.TEXT_BODY} font-extrabold').style(f'color: {Theme.SUCCESS_TEXT};')

                            # Photo box
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                with ui.row().classes('items-center gap-3'):
                                    ui.html(f'''
                                        <div style="
                                            width: 38px;
                                            height: 38px.
                                            border-radius: 6px.
                                            background: #e2e8f0.
                                            color: {Theme.TEXT_SECONDARY}.
                                            display: inline-flex.
                                            align-items: center.
                                            justify-content: center.
                                            font-size: 11px.
                                            font-weight: 800.
                                        ">IMG</div>
                                    ''')
                                    with ui.column().classes('gap-0.5'):
                                        ui.label('Doorstep Photo Attached').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                        ui.html(f'<span style="font-size: 11px; font-weight: 600; color: {Theme.SUCCESS_TEXT};">✓ Package handed to customer</span>')

                            # Confirm drop-off button
                            ui.button('Confirm Drop-off', on_click=lambda: self.on_confirm_dropoff() if self.on_confirm_dropoff else None, icon='check').classes(
                                f'w-full {Theme.get_button_classes("success", "md", True)} py-3 text-sm mt-3'
                            ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                    # Exception card
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.DANGER_BG}] border border-[{Theme.DANGER_BORDER}]'
                    ):
                        with ui.column().classes('w-full gap-3'):
                            ui.html(f'''
                                <div style="display: flex; align-items: center; gap: 6px;">
                                    <span style="
                                        width: 0;
                                        height: 0.
                                        border-left: 5px solid transparent.
                                        border-right: 5px solid transparent.
                                        border-bottom: 9px solid {Theme.DANGER}.
                                    "></span>
                                    <span style="font-size: 14px; font-weight: 800; color: {Theme.DANGER_TEXT};">Delivery Exception / Unreachable</span>
                                </div>
                            ''')
                            ui.label('Failure Reason').classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.DANGER_TEXT};')
                            ui.label('Customer unreachable').classes(
                                f'{Theme.TEXT_BODY} font-medium'
                            ).style(f'background: white; border: 1px solid {Theme.DANGER_BORDER}; border-radius: 6px; padding: 9px 12px;')
                            ui.button('Log Failed Contact Attempt (0/3)', on_click=lambda: self.on_log_attempt() if self.on_log_attempt else None).classes(
                                f'w-full px-4 py-2.5 text-sm font-medium '
                                f'bg-transparent border border-[{Theme.DANGER}] text-[{Theme.DANGER}] rounded-[10px] hover:bg-[{Theme.DANGER_BG}]'
                            ).style('font-size: 12px;')
                            ui.html(f'''
                                <div style="text-align: center; font-size: 12px; font-weight: 700; color: {Theme.DANGER_TEXT}; text-decoration: underline;">
                                    Shipper Emergency Dispatch (1900-1234)
                                </div>
                            ''')

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class ShipperShiftCashLedgerScreen:
    """
    Shipper Shift Cash Ledger Screen component matching figma/screens/uc10-shift-cash-ledger.html

    Features:
    - 430px max-width mobile shell with bg-page background
    - Ledger header with back button, title, avatar
    - Shift subbar with shift ID and status badge
    - Unremitted COD card with big VND amount, progress bar, cap pills
    - Today's Collections section with collection box
    - Shift Cash Settlement with deposit input, formatted amount, match indicator
    - Hub cashier drop info box
    - Reconcile Shift Cash button (primary)
    """

    def __init__(
        self,
        on_reconcile: Callable = None,
        on_back: Callable = None,
        classes: str = '',
    ):
        self.on_reconcile = on_reconcile
        self.on_back = on_back
        self.classes = classes
        self._container: Optional[ui.element] = None

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Mobile shell - 430px max-width
        with ui.column().classes('w-full max-w-[430px] mx-auto my-4 sm:my-8'):
            with ui.element('div').classes(
                f'w-full rounded-[18px] '
                f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] overflow-hidden'
            ) as shell:
                shell.__enter__()
                shell.style(f'background: {Theme.BACKGROUND};')

                # Ledger header
                with ui.row().classes('w-full items-center justify-between px-4 py-3 border-b border-[#e2e6ee] bg-white'):
                    with ui.row().classes('items-center gap-3'):
                        ui.button(icon='arrow_back', on_click=lambda: self.on_back() if self.on_back else None).props('flat round dense').classes(
                            f'text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.MUTED_BG}]'
                        )
                        with ui.column().classes('gap-0'):
                            ui.label('Shift Cash Ledger — SHP-001').classes(f'{Theme.TEXT_BODY} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                            ui.label('● END-OF-SHIFT SETTLEMENT').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.SUCCESS_TEXT};')
                    ui.html(f'''
                        <div style="
                            width: 32px;
                            height: 32px.
                            border-radius: 50%.
                            background: {Theme.PRIMARY}.
                            color: white.
                            display: flex.
                            align-items: center.
                            justify-content: center.
                        ">👤</div>
                    ''')

                # Shift subbar
                with ui.row().classes('w-full items-center justify-between px-4 py-2 border-b border-[#e2e6ee] bg-white'):
                    ui.label('SHP-001 &bull; COD Ledger').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.html(f'''
                        <span style="
                            display: inline-flex;
                            align-items: center.
                            gap: 4px.
                            padding: 2px 8px.
                            background: {Theme.SUCCESS_BG}.
                            border: 1px solid {Theme.SUCCESS_BORDER}.
                            border-radius: 999px.
                            color: {Theme.SUCCESS_TEXT}.
                            font-size: 10px.
                            font-weight: 700.
                        ">
                            <span style="
                                width: 6px;
                                height: 6px.
                                border-radius: 50%.
                                background: {Theme.SUCCESS_TEXT}.
                            "></span>
                            SHIFT ACTIVE
                        </span>
                    ''')

                # Ledger body
                with ui.column().classes('w-full p-4 gap-4'):

                    # Unremitted COD card
                    with ui.element('div').classes(
                        f'w-full p-4 rounded-[10px] '
                        f'bg-[{Theme.PRIMARY_SOFT}] border border-[{Theme.PRIMARY_BORDER}]'
                    ):
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('UNREMITTED COD CASH').classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider').style(f'color: {Theme.PRIMARY};')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        gap: 2px.
                                        padding: 2px 8px.
                                        background: {Theme.SUCCESS_BG}.
                                        border: 1px solid {Theme.SUCCESS_BORDER}.
                                        border-radius: 999px.
                                        color: {Theme.SUCCESS_TEXT}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">✓ Wallet Secure</span>
                                ''')

                            ui.label('222,500 VND').classes(f'{Theme.TEXT_MONO} text-4xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')

                            with ui.row().classes('w-full items-center justify-between text-sm text-[{Theme.TEXT_SECONDARY}]'):
                                ui.label('Limit Utilized: <strong>44.5%</strong>')
                                ui.label('Max <strong>500,000 VND</strong>')

                            # Progress bar
                            with ui.element('div').classes(
                                f'w-full h-2 bg-[#e5e7eb] rounded-[999px] overflow-hidden'
                            ):
                                ui.element('div').classes('h-full rounded-[999px]').style(f'width: 44.5%; background: {Theme.PRIMARY};')

                            # Cap pills
                            with ui.row().classes('w-full gap-2'):
                                for text in ['COD Cap: 500,000 VND per order', 'Cash in Wallet / Pocket']:
                                    ui.html(f'''
                                        <div style="
                                            flex: 1;
                                            padding: 7px 9px.
                                            background: white.
                                            border: 1px solid {Theme.BORDER_LIGHT}.
                                            border-radius: 6px.
                                            font-size: 11px.
                                            font-weight: 700.
                                            color: {Theme.TEXT_SECONDARY}.
                                            text-align: center.
                                        ">{text}</div>
                                    ''')

                    # Today's Collections
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[10px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Today\'s Collections').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        padding: 2px 7px.
                                        background: {Theme.MUTED_BG}.
                                        border: 1px solid {Theme.BORDER_LIGHT}.
                                        border-radius: 999px.
                                        color: {Theme.TEXT_SECONDARY}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">1</span>
                                ''')
                                ui.label('SETTLED ON DELIVERY').classes(f'{Theme.TEXT_CAPTION} font-extrabold').style(f'color: {Theme.INFO_TEXT};')

                            # Collection box
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] '
                                f'border-t-3 bg-white'
                            ):
                                ui.element('div').style(f'border-top: 3px solid #137a48;')
                                with ui.column().classes('w-full gap-2'):
                                    with ui.row().classes('w-full items-start justify-between gap-2'):
                                        with ui.row().classes('items-center gap-2'):
                                            ui.html(f'''
                                                <div style="
                                                    text-align: center;
                                                    padding: 8px 10px.
                                                    background: {Theme.INFO_BG}.
                                                    color: {Theme.INFO_TEXT}.
                                                    font-family: {Theme.FONT_MONO}.
                                                    font-weight: 800.
                                                    font-size: 13px.
                                                    border-radius: 6px.
                                                    white-space: pre.
                                                ">ORD-\n0001</div>
                                            ''')
                                            ui.html(f'''
                                                <span style="
                                                    display: inline-flex;
                                                    align-items: center.
                                                    padding: 2px 8px.
                                                    background: {Theme.MUTED_BG}.
                                                    border: 1px solid {Theme.BORDER_LIGHT}.
                                                    border-radius: 999px.
                                                    color: {Theme.TEXT_SECONDARY}.
                                                    font-size: 10px.
                                                    font-weight: 700.
                                                ">COD Collection</span>
                                            ''')
                                        ui.html(f'''
                                            <div style="text-align: right;">
                                                <div style="font-size: 15px; font-weight: 800; color: {Theme.SUCCESS_TEXT};">+222,500 VND</div>
                                                <div style="font-family: {Theme.FONT_MONO}; font-size: 11px; color: {Theme.TEXT_MUTED};">RCPT-A19F2</div>
                                            </div>
                                        ''')
                                    ui.label('Nguyen Van A').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('123 Le Loi, D1').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                                    with ui.row().classes('w-full items-center justify-between text-sm pt-2 border-t border-[#eef0f4]'):
                                        ui.label('Timestamp: <strong>12:48 PM</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                        ui.html(f'''
                                            <span style="
                                                display: inline-flex;
                                                align-items: center.
                                                padding: 2px 7px.
                                                background: {Theme.SUCCESS_BG}.
                                                border: 1px solid {Theme.SUCCESS_BORDER}.
                                                border-radius: 999px.
                                                color: {Theme.SUCCESS_TEXT}.
                                                font-family: {Theme.FONT_MONO}.
                                                font-size: 11px.
                                                font-weight: 700.
                                            ">OTP-4821</span>
                                        ''')

                    # Shift Cash Settlement
                    with ui.element('div').classes(
                        f'w-full bg-white rounded-[10px] '
                        f'shadow-[0_2px_10px_rgba(15,23,42,0.05)] border border-[#e2e6ee] p-4'
                    ):
                        with ui.column().classes('w-full gap-3'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label('Shift Cash Settlement').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center.
                                        padding: 2px 8px.
                                        background: {Theme.WARNING_BG}.
                                        border: 1px solid {Theme.WARNING_BG}.
                                        border-radius: 999px.
                                        color: {Theme.WARNING_TEXT}.
                                        font-size: 10px.
                                        font-weight: 800.
                                        text-transform: uppercase.
                                    ">Pending Drop</span>
                                ''')

                            ui.label('Shift Cash Deposit (VND)').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')

                            # Deposit input box
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_MEDIUM}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                with ui.row().classes('w-full items-center justify-between'):
                                    ui.label('222500').classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                                    ui.label('VND').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                            with ui.row().classes('w-full items-center justify-between text-sm'):
                                ui.label('Formatted: <strong>222,500 VND</strong>').classes(f'text-[{Theme.TEXT_SECONDARY}]')
                                ui.label('Match Full Unremitted').classes(f'font-extrabold').style(f'color: {Theme.PRIMARY};')

                            # Hub cashier drop info
                            with ui.element('div').classes(
                                f'w-full p-3 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}]'
                            ):
                                ui.label('Hub Cashier Drop / Smart Locker Deposit').classes(f'{Theme.TEXT_BODY_SM} font-extrabold').style(f'color: {Theme.INFO_TEXT};')
                                ui.label('Designated terminal: HUB-001 (Main Intake Bay)').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}] mt-1')

                            # Reconcile button
                            ui.button('RECONCILE SHIFT CASH', on_click=lambda: self.on_reconcile() if self.on_reconcile else None).classes(
                                f'w-full {Theme.get_button_classes("primary", "md", True)} py-3 text-sm'
                            ).style('font-size: 13px; padding-top: 12px; padding-bottom: 12px;')

                            ui.label('Requires cashier physical handoff confirmation or automated smart deposit scan.').classes(
                                f'text-center {Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}] mt-2'
                            )

                shell.__exit__(None, None, None)

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)


class FinancialReportsBlankScreen:
    """
    Financial Reports Blank State Screen component matching figma/screens/financial-reports-blank.html

    Features:
    - 1240px max-width blank wrap
    - Header with title, subtitle, export button (outline with chevron)
    - Sub-tabs: Sales & Revenue, Kitchen Capacity, Delivery Transit, COD Cash Audit (active)
    - Filter strip with select chips (date range, hub, status) and Generate Report button
    - 4 KPI blank cards with colored top borders (brand-primary, success, danger, slate)
    - Empty panel for COD Settlement Summary by Hub with dropzone
    - Empty panel for Shift Dispatch & Courier COD Reconciliation Ledger with table header and dropzone
    - Pagination controls (disabled)
    """

    def __init__(
        self,
        on_generate: Callable = None,
        on_export: Callable = None,
        on_tab_change: Callable = None,
        classes: str = '',
    ):
        self.on_generate = on_generate
        self.on_export = on_export
        self.on_tab_change = on_tab_change
        self.classes = classes
        self._container: Optional[ui.element] = None
        self._active_tab = 'cod_cash_audit'

    def __enter__(self):
        self._container = ui.column().classes(f'w-full min-h-screen bg-[{Theme.BACKGROUND}] {self.classes}')
        self._container.__enter__()

        # Blank wrap - 1240px max-width
        with ui.column().classes('w-full max-w-[1240px] mx-auto px-4 sm:px-5 py-4 sm:py-6'):

            # Blank head
            with ui.row().classes('w-full items-center justify-between flex-wrap gap-3 mb-4'):
                with ui.column().classes('gap-0.5'):
                    ui.label('MANAGEMENT &amp; FINANCIAL REPORTS').classes(f'{Theme.TEXT_H4} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Operational Analytics, Hub Capacity &amp; Financial Reconciliation').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                ui.button('Export Report', on_click=lambda: self.on_export() if self.on_export else None, icon='keyboard_arrow_down').classes(
                    f'{Theme.get_button_classes("outline", "md", False)} px-4 py-2 text-sm gap-1'
                ).style('font-size: 12.5px;')

            # Sub tabs
            with ui.row().classes('w-full flex-wrap gap-2 mb-4'):
                tabs = [
                    ('Sales &amp; Revenue', 'sales_revenue'),
                    ('Kitchen Capacity', 'kitchen_capacity'),
                    ('Delivery Transit', 'delivery_transit'),
                    ('COD Cash Audit', 'cod_cash_audit'),
                ]
                for label, tab_id in tabs:
                    is_active = tab_id == self._active_tab
                    ui.button(label, on_click=lambda t=tab_id: self._on_tab_click(t)).classes(
                        f'px-4 py-2 rounded-[6px] border {Theme.TEXT_BODY_SM} font-extrabold '
                        f'{"bg-[{Theme.PRIMARY}] text-white border-[{Theme.PRIMARY}]" if is_active else "bg-white border-[{Theme.BORDER_LIGHT}] text-[{Theme.TEXT_SECONDARY}] hover:bg-[{Theme.SUBTLE_BG}]"}'
                    ).style('font-size: 12.5px;')

            # Filter strip
            with ui.element('div').classes(
                f'w-full p-3 sm:p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
            ):
                with ui.row().classes('w-full items-center justify-between flex-wrap gap-3'):
                    with ui.row().classes('flex-wrap gap-2'):
                        select_chips = [
                            'Nov 01, 2026 – Nov 28, 2026',
                            'Hub: All Locations (4)',
                            'Status: All Records',
                        ]
                        for chip_text in select_chips:
                            ui.html(f'''
                                <span style="
                                    display: inline-flex;
                                    align-items: center;
                                    gap: 8px;
                                    padding: 8px 12px;
                                    background: white;
                                    border: 1px solid {Theme.BORDER_MEDIUM};
                                    border-radius: 6px;
                                    font-size: 12.5px;
                                    font-weight: 600;
                                ">
                                    {chip_text}
                                    <span style="
                                        width: 0;
                                        height: 0;
                                        border-left: 4px solid transparent;
                                        border-right: 4px solid transparent;
                                        border-top: 5px solid {Theme.TEXT_MUTED};
                                    "></span>
                                </span>
                            ''')
                    ui.button('Generate Report', on_click=lambda: self.on_generate() if self.on_generate else None).classes(
                        f'{Theme.get_button_classes("primary", "md", False)} px-4 py-2 text-sm'
                    ).style('font-size: 12.5px; padding: 9px 14px;')

            # KPI 4 blank cards
            with ui.row().classes('w-full gap-4 flex-wrap'):
                kpi_cards = [
                    {
                        'label': 'TOTAL COD EXPECTED',
                        'badge': 'COD',
                        'badge_color': 'warning',
                        'value': '— ₫',
                        'subtext': 'No data generated yet',
                        'top_color': Theme.PRIMARY,
                    },
                    {
                        'label': 'SETTLED CASH',
                        'badge': '✓',
                        'badge_color': 'success',
                        'value': '— ₫',
                        'subtext': 'No data generated yet',
                        'top_color': '#137a48',
                    },
                    {
                        'label': 'UNRECONCILED VARIANCE',
                        'badge': '!',
                        'badge_color': 'neutral',
                        'value': '— ₫',
                        'subtext': 'No variance data',
                        'top_color': '#c81e1e',
                    },
                    {
                        'label': 'PENDING SETTLEMENTS',
                        'badge': '#',
                        'badge_color': 'neutral',
                        'value': '0 batches',
                        'subtext': 'No data generated yet',
                        'top_color': '#64748b',
                    },
                ]
                for kpi in kpi_cards:
                    badge_color_map = {
                        'warning': (Theme.WARNING_BG, Theme.WARNING_TEXT),
                        'success': (Theme.SUCCESS_BG, Theme.SUCCESS_TEXT),
                        'neutral': (Theme.MUTED_BG, Theme.TEXT_SECONDARY),
                    }
                    badge_bg, badge_text = badge_color_map[kpi['badge_color']]
                    with ui.element('div').classes(
                        f'flex-1 min-w-[240px] p-4 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white'
                    ) as card:
                        card.__enter__()
                        card.style(f'border-top: 3px solid {kpi["top_color"]}; box-shadow: {Theme.SHADOW_CARD};')
                        with ui.column().classes('w-full gap-2'):
                            with ui.row().classes('w-full items-center justify-between'):
                                ui.label(kpi['label']).classes(f'{Theme.TEXT_CAPTION} font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]')
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 6px;
                                        background: {badge_bg};
                                        border: 1px solid {badge_bg};
                                        border-radius: 999px;
                                        color: {badge_text};
                                        font-size: 10px;
                                        font-weight: 700.
                                    ">{kpi['badge']}</span>
                                ''')
                            ui.label(kpi['value']).classes(f'{Theme.TEXT_MONO} text-2xl font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                            if kpi['badge_color'] == 'neutral' and kpi['badge'] == '!':
                                ui.html(f'''
                                    <span style="
                                        display: inline-flex;
                                        align-items: center;
                                        padding: 2px 6px.
                                        background: {Theme.MUTED_BG};
                                        border: 1px solid {Theme.BORDER_LIGHT}.
                                        border-radius: 999px.
                                        color: {Theme.TEXT_SECONDARY}.
                                        font-size: 11px.
                                        font-weight: 700.
                                    ">{kpi['subtext']}</span>
                                ''')
                            else:
                                ui.label(kpi['subtext']).classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')
                        card.__exit__(None, None, None)

            # Empty panel - COD Settlement Summary by Hub
            with ui.element('div').classes(
                f'w-full p-5 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white mt-4'
            ):
                with ui.column().classes('w-full gap-3'):
                    ui.label('COD SETTLEMENT SUMMARY BY HUB').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Real-time performance across 4 operational dispatch kitchens in Ho Chi Minh City').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                    # Empty dropzone
                    with ui.element('div').classes(
                        f'w-full p-10 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-[{Theme.SUBTLE_BG}] text-center mt-4'
                    ):
                        ui.html(f'''
                            <div style="
                                width: 34px;
                                height: 34px;
                                border-radius: 6px;
                                background: {Theme.MUTED_BG};
                                color: {Theme.TEXT_MUTED};
                                display: inline-flex;
                                align-items: center;
                                justify-content: center;
                                font-size: 11px;
                                font-weight: 800;
                                margin: 0 auto 8px;
                            ">HUB</div>
                        ''')
                        ui.label('No Report Generated Yet').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('Select a date range and click \'Generate Report\' to view hub settlement summary.').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}] mt-1')

            # Empty panel - Shift Dispatch & Courier COD Reconciliation Ledger
            with ui.element('div').classes(
                f'w-full p-5 rounded-[10px] border border-[{Theme.BORDER_LIGHT}] bg-white mt-4 pb-4'
            ):
                with ui.column().classes('w-full gap-3'):
                    ui.label('SHIFT DISPATCH &amp; COURIER COD RECONCILIATION LEDGER').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                    ui.label('Detailed dispatch handover balances audited by shift supervisor').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}]')

                    # Table header
                    with ui.element('div').classes(
                        f'w-full p-3 rounded-[6px] bg-[{Theme.SUBTLE_BG}] '
                        f'border-t border-[{Theme.BORDER_LIGHT}] border-b border-[{Theme.BORDER_LIGHT}]'
                    ):
                        with ui.row().classes('w-full gap-2 text-xs font-extrabold uppercase tracking-wider text-[{Theme.TEXT_MUTED}]'):
                            headers = ['BATCH ID', 'HUB LOCATION', 'COURIER / PARTNER', 'EXPECTED COD', 'COLLECTED', 'VARIANCE', 'STATUS', 'ACTIONS']
                            for i, h in enumerate(headers):
                                ui.label(h).classes(f'flex-1 min-w-[80px] {"text-right" if i == 7 else ""}')

                    # Empty dropzone for ledger
                    with ui.element('div').classes(
                        f'w-full p-8 rounded-b-[10px] border border-[{Theme.BORDER_LIGHT}] border-t-0 bg-[{Theme.SUBTLE_BG}] text-center'
                    ):
                        ui.html(f'''
                            <div style="
                                width: 34px;
                                height: 34px;
                                border-radius: 6px;
                                background: {Theme.MUTED_BG};
                                color: {Theme.TEXT_MUTED};
                                display: inline-flex;
                                align-items: center;
                                justify-content: center;
                                font-size: 11px;
                                font-weight: 800;
                                margin: 0 auto 8px;
                            ">LED</div>
                        ''')
                        ui.label('No reconciliation records found').classes(f'{Theme.TEXT_H5} font-extrabold text-[{Theme.TEXT_PRIMARY}]')
                        ui.label('Run a report above to load courier handover records.').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_MUTED}] mt-1')

                    # Pagination
                    with ui.row().classes('w-full items-center justify-between pt-3 text-sm text-[{Theme.TEXT_MUTED}]'):
                        ui.label('Showing 0 of 0 shift audit records')
                        with ui.row().classes('gap-2'):
                            ui.button('Previous', on_click=lambda: None).props('flat outline').classes(
                                f'px-3 py-1 text-sm disabled:opacity-50'
                            ).props('disabled')
                            ui.button('Next', on_click=lambda: None).props('flat outline').classes(
                                f'px-3 py-1 text-sm disabled:opacity-50'
                            ).props('disabled')

        return self

    def _on_tab_click(self, tab_id: str):
        self._active_tab = tab_id
        if self.on_tab_change:
            self.on_tab_change(tab_id)

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self._container:
            self._container.__exit__(exc_type, exc_val, exc_tb)