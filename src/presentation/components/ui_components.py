"""Reusable UI components for SaigonBite (author: 524H0003)."""
from __future__ import annotations

from nicegui import ui
from typing import Callable, Optional, Any
from dataclasses import dataclass, field


class Theme:
    """Centralized design tokens for SaigonBite - Mobile First approach."""
    
    # Colors
    PRIMARY = '#A33900'           # Deep orange
    PRIMARY_LIGHT = '#CC4900'     # Lighter orange for buttons
    PRIMARY_BG = '#FFF4ED'        # Light orange background
    PRIMARY_LIGHT_BG = '#FFDBCE'  # Lighter orange background (hub pill, pending chips)
    PRIMARY_BORDER_LIGHT = '#FFB599'  # Light orange border (86 item button)
    SECONDARY = '#006398'         # Blue
    SECONDARY_BG = '#EFF8FF'      # Light blue background
    BACKGROUND = '#F9F9FF'        # Page background
    SURFACE = '#FFFFFF'           # Card/surface background
    INPUT_BG = '#F0F3FF'          # Input background
    BORDER = '#D8E3FB'            # Border color
    BORDER_LIGHT = '#E0E0E0'      # Light border
    TEXT_PRIMARY = '#111C2D'      # Primary text
    TEXT_SECONDARY = '#6B7280'    # Secondary text
    TEXT_MUTED = '#9CA3AF'        # Muted text
    TEXT_DARK = '#263143'         # Dark secondary text (kitchen/delivery)
    ERROR = '#EF4444'             # Error red
    ERROR_DARK = '#BA1A1A'        # Dark error red (kitchen/delivery)
    ERROR_BG = '#FEF2F2'          # Light error background
    ERROR_BORDER = '#FECACA'      # Light error border
    SUCCESS = '#10B981'           # Success green
    SUCCESS_DARK = '#00855B'      # Dark success green (kitchen/delivery)
    SUCCESS_DARKER = '#006947'    # Darker success green (cooked chip)
    SUCCESS_LIGHT = '#6FFBBE'     # Light success green (cooked chip bg)
    SUCCESS_BG = '#ECFDF5'        # Light success background
    SUCCESS_BORDER = '#A7F3D0'    # Light success border
    SUCCESS_TEXT = '#059669'      # Success text color
    WARNING = '#F59E0B'           # Warning amber

    # Additional background colors
    BG_SECONDARY_LIGHT = '#E7EEFF'  # Light secondary background
    BG_TERTIARY_LIGHT = '#DEE8FF'   # Tertiary background
    BG_QUATERNARY_LIGHT = '#D8E3FB' # Quaternary background
    OVERLAY_SCRIM_DARK = '#0F172A/65'  # Dark overlay scrim
    DIVIDER_LIGHT = '#E2BFB2/30'    # Light divider border
    
    # Gradients
    GRADIENT_PRIMARY = 'linear-gradient(90deg, #A33900, #006398)'
    GRADIENT_PRIMARY_REVERSE = 'linear-gradient(90deg, #006398, #A33900)'
    
    # Shadows
    SHADOW_SM = '0 1px 2px 0 rgb(0 0 0 / 0.05)'
    SHADOW_MD = '0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -2px rgb(0 0 0 / 0.1)'
    SHADOW_LG = '0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -4px rgb(0 0 0 / 0.1)'
    SHADOW_XL = '0 20px 25px -5px rgb(0 0 0 / 0.1), 0 8px 10px -6px rgb(0 0 0 / 0.1)'
    
    # Border Radius
    RADIUS_SM = '4px'
    RADIUS_MD = '8px'
    RADIUS_LG = '12px'
    RADIUS_XL = '16px'
    RADIUS_FULL = '9999px'
    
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
    FONT_SANS = 'Inter, system-ui, sans-serif'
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
    CARD_BASE = 'bg-white rounded-xl shadow-md border border-gray-100 overflow-hidden'
    CARD_PADDING = 'p-4 sm:p-6'
    CARD_GRADIENT_TOP = 'relative overflow-hidden'
    
    # Input
    INPUT_BASE = 'w-full bg-[#F0F3FF] border border-gray-200 rounded-lg px-4 transition-colors duration-200'
    INPUT_FOCUS = 'focus:outline-none focus:ring-2 focus:ring-[#A33900] focus:border-transparent'
    INPUT_ERROR = 'border-red-500 focus:ring-red-500'
    INPUT_HEIGHT_SM = 'h-10'    # 40px
    INPUT_HEIGHT_MD = 'h-12'    # 48px - Mobile standard
    INPUT_HEIGHT_LG = 'h-14'    # 56px
    
    # Button
    BTN_BASE = 'font-semibold rounded-lg transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2'
    BTN_PRIMARY = 'bg-[#A33900] text-white hover:bg-[#CC4900] focus:ring-[#A33900]'
    BTN_SECONDARY = 'bg-[#006398] text-white hover:bg-[#005280] focus:ring-[#006398]'
    BTN_OUTLINE = 'bg-transparent border-2 border-[#A33900] text-[#A33900] hover:bg-[#A33900] hover:text-white focus:ring-[#A33900]'
    BTN_GHOST = 'bg-transparent text-[#A33900] hover:bg-[#FEF3F0] focus:ring-[#A33900]'
    BTN_DANGER = 'bg-[#EF4444] text-white hover:bg-[#DC2626] focus:ring-[#EF4444]'
    BTN_HEIGHT_SM = 'h-10 px-3 text-sm'    # 40px
    BTN_HEIGHT_MD = 'h-12 px-4 text-base'   # 48px - Mobile standard
    BTN_HEIGHT_LG = 'h-14 px-6 text-lg'     # 56px
    BTN_FULL_WIDTH = 'w-full'
    
    # Badge
    BADGE_BASE = 'inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-semibold'
    BADGE_PRIMARY = 'bg-[#FEF3F0] text-[#A33900]'
    BADGE_SECONDARY = 'bg-[#E7EEFF] text-[#006398]'
    BADGE_SUCCESS = 'bg-[#ECFDF5] text-[#10B981]'
    BADGE_WARNING = 'bg-[#FFFBE6] text-[#F59E0B]'
    BADGE_DANGER = 'bg-[#FEF2F2] text-[#EF4444]'
    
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
    TEXT_CAPTION = 'text-xs text-gray-500'
    
    # Page
    PAGE_CONTAINER = 'w-full min-h-screen bg-[#F9F9FF]'
    PAGE_CONTENT = 'w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 sm:py-12'
    PAGE_CARD_MAX_WIDTH = 'max-w-[576px]'
    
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
        return ui.html('''
            <div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 0; overflow: hidden;">
                <div style="position: absolute; top: -100px; left: 50%; transform: translateX(-50%); width: 384px; height: 384px; border-radius: 50%; background: rgba(163, 57, 0, 0.1); filter: blur(64px);"></div>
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
        
        # Add gradient top border via style if enabled
        if self.gradient_top:
            self._card.style(f'border-top: 3px solid transparent; border-image: {Theme.GRADIENT_PRIMARY} 1;')
            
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
            with ui.row().classes('w-full justify-center gap-2 mb-6 flex-wrap') as indicator:
                for i, step in enumerate(self.steps):
                    with ui.column().classes('items-center') as step_col:
                        circle = ui.label(str(i + 1)).classes(
                            f'w-8 h-8 rounded-full flex items-center justify-center text-sm font-medium '
                            f'{"bg-[#A33900] text-white" if i == self._current_step else "bg-gray-200 text-gray-500"}'
                        )
                        self._step_circles.append(circle)
                        label = ui.label(step).classes('text-xs text-center mt-1 text-gray-600')
                        self._step_labels.append(label)
                        if i < len(self.steps) - 1:
                            ui.icon('chevron_right').classes('text-gray-300 -mt-4')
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
        for i, (circle, label) in enumerate(zip(self._step_circles, self._step_labels)):
            if i == self._current_step:
                circle.classes(remove='bg-gray-200 text-gray-500')
                circle.classes(add='bg-[#A33900] text-white')
                label.classes(remove='text-gray-600')
                label.classes(add='text-[#A33900] font-medium')
            elif i < self._current_step:
                circle.classes(remove='bg-gray-200 text-gray-500')
                circle.classes(add='bg-[#10B981] text-white')
                label.classes(remove='text-gray-600')
                label.classes(add='text-[#10B981]')
            else:
                circle.classes(remove='bg-[#A33900] text-white bg-[#10B981] text-white')
                circle.classes(add='bg-gray-200 text-gray-500')
                label.classes(remove='text-[#A33900] font-medium text-[#10B981]')
                label.classes(add='text-gray-600')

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
        self._table.style('''
            --q-table-header-bg: #F9FAFC;
            --q-table-header-color: #111C2D;
            --q-table-row-hover-bg: #F0F3FF;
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
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_SUCCESS} border border-transparent rounded-lg gap-3') as alert:
            ui.icon('check_circle').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-[#10B981]')
        return alert

    @staticmethod
    def error(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_DANGER} border border-transparent rounded-lg gap-3') as alert:
            ui.icon('error').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-[#EF4444]')
        return alert

    @staticmethod
    def warning(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_WARNING} border border-transparent rounded-lg gap-3') as alert:
            ui.icon('warning').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-[#F59E0B]')
        return alert

    @staticmethod
    def info(message: str, dismissible: bool = True) -> ui.element:
        with ui.row().classes(f'w-full p-4 {Theme.BADGE_SECONDARY} border border-transparent rounded-lg gap-3') as alert:
            ui.icon('info').classes('text-xl')
            ui.label(message).classes('flex-1')
            if dismissible:
                ui.button(icon='close', on_click=lambda: alert.delete()).props('flat dense').classes('text-[#006398]')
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
        with self._dialog, ui.card().classes('p-6 gap-4'):
            ui.label(self.title).classes('text-h6')
            ui.label(self.message).classes('text-body1 text-gray-600')
            with ui.row().classes('w-full justify-end gap-2'):
                ui.button('Cancel', on_click=self._handle_cancel).props('flat').classes('text-gray-600')
                ui.button('Confirm', on_click=self._handle_confirm).classes('bg-red-600 text-white')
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
        'uc14': {'height': '122px', 'radius': '12px', 'top_border': '3px'},
        'uc16': {'height': '148px', 'radius': '12px', 'top_border': '3px'},
        'default': {'height': '120px', 'radius': '12px', 'top_border': '3px'},
    }

    # Top border colors for different metrics (from SVG)
    TOP_BORDER_COLORS = {
        'primary': '#A33900',      # Orange - primary metric
        'secondary': '#006398',    # Blue - secondary metric
        'success': '#10B981',      # Green - positive metric
        'warning': '#F59E0B',      # Amber - warning metric
        'info': '#6366F1',         # Indigo - info metric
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
            'bg': '#F0F3FF',
            'border': 'none',
            'height': '64px',
            'radius': '12px',
            'padding': 'px-4 sm:px-6',
        },
        'uc16': {
            'bg': '#FFFFFF',
            'border': '#E2E8F0',
            'height': '64px',
            'radius': '12px',
            'padding': 'px-4 sm:px-6',
        },
        'default': {
            'bg': '#FFFFFF',
            'border': '#E2E8F0',
            'height': '64px',
            'radius': '12px',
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
    
    UC14 Status Variants:
    - Available/Active: Green (#059669 bg, white text) / #D1FAE5 bg #065F46 text
    - Out of Stock: Orange (#CC4900 bg, white text) / #FEF3F0 bg #CC4900 text
    - Archived: Slate/Gray (#6B7280 bg, white text) / #F3F4F6 bg #374151 text
    
    UC16 Status Variants:
    - Pending: Orange (#F59E0B bg, white text) / #FFFBE6 bg #F59E0B text
    - In Transit: Blue (#3B82F6 bg, white text) / #EFF6FF bg #3B82F6 text
    - Completed: Green (#10B981 bg, white text) / #ECFDF5 bg #10B981 text
    """

    # UC14 Brand Management Statuses
    UC14_STATUSES = {
        'active': {'bg': '#ECFDF5', 'text': '#065F46', 'icon': 'check_circle', 'label': 'Active'},
        'inactive': {'bg': '#F3F4F6', 'text': '#374151', 'icon': 'pause_circle', 'label': 'Inactive'},
        'archived': {'bg': '#F3F4F6', 'text': '#6B7280', 'icon': 'archive', 'label': 'Archived'},
        'draft': {'bg': '#EFF6FF', 'text': '#1E40AF', 'icon': 'edit', 'label': 'Draft'},
    }

    # UC16 Financial/Delivery Statuses
    UC16_STATUSES = {
        'pending': {'bg': '#FFFBE6', 'text': '#F59E0B', 'icon': 'schedule', 'label': 'Pending'},
        'in_transit': {'bg': '#EFF6FF', 'text': '#3B82F6', 'icon': 'local_shipping', 'label': 'In Transit'},
        'delivered': {'bg': '#ECFDF5', 'text': '#10B981', 'icon': 'check_circle', 'label': 'Delivered'},
        'completed': {'bg': '#ECFDF5', 'text': '#10B981', 'icon': 'task_alt', 'label': 'Completed'},
        'cancelled': {'bg': '#FEF2F2', 'text': '#EF4444', 'icon': 'cancel', 'label': 'Cancelled'},
        'failed': {'bg': '#FEF2F2', 'text': '#EF4444', 'icon': 'error', 'label': 'Failed'},
    }

    # KDS Statuses (UC8)
    KDS_STATUSES = {
        'pending': {'bg': '#FFFBE6', 'text': '#F59E0B', 'icon': 'schedule', 'label': 'Pending'},
        'cooking': {'bg': '#EFF6FF', 'text': '#3B82F6', 'icon': 'restaurant', 'label': 'Cooking'},
        'ready': {'bg': '#ECFDF5', 'text': '#10B981', 'icon': 'check_circle', 'label': 'Ready'},
        'staged': {'bg': '#F3E8FF', 'text': '#8B5CF6', 'icon': 'inventory', 'label': 'Staged'},
        'completed': {'bg': '#ECFDF5', 'text': '#10B981', 'icon': 'task_alt', 'label': 'Completed'},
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
    
    Desktop: 580×700, rx=16, scrim overlay
    Mobile: Full-width, rx=16 (top only), scrim overlay
    """

    DESKTOP_WIDTH = '580px'
    DESKTOP_MAX_HEIGHT = '700px'
    MOBILE_MAX_HEIGHT = '90vh'
    BORDER_RADIUS = '16px'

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
                'shadow-xl',
                self.classes,
            ]
            self._card = ui.card().classes(' '.join(card_classes))
            self._card.__enter__()

            # Header
            if self.title:
                with ui.row().classes('w-full items-start justify-between p-4 sm:p-6 border-b border-gray-100'):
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
            'primary': '#A33900',
            'secondary': '#006398',
            'success': '#10B981',
            'warning': '#F59E0B',
            'info': '#6366F1',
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
            'rounded-xl',
            'shadow-md',
            'border',
            'border-gray-100',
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
            ui.label(self.label).classes(f'{Theme.TEXT_CAPTION} uppercase tracking-wider text-gray-500')
            left.__exit__(None, None, None)

            right = ui.column().classes('items-end')
            right.__enter__()
            if self.icon:
                ui.icon(self.icon).classes(f'text-2xl text-gray-300')
            right.__exit__(None, None, None)

        # Main value
        ui.label(self.value).classes(f'{Theme.TEXT_3XL} font-extrabold text-gray-900')

        # Trend
        if self.trend:
            trend_color = {
                'up': '#10B981',
                'down': '#EF4444',
                'neutral': '#6B7280',
            }.get(self.trend, '#6B7280')
            trend_icon = {'up': 'trending_up', 'down': 'trending_down', 'neutral': 'remove'}.get(self.trend, 'remove')
            with ui.row().classes('items-center gap-1 mt-2'):
                ui.icon(trend_icon).classes(f'text-sm text-[{trend_color}]')
                if self.trend_value:
                    ui.label(self.trend_value).classes(f'{Theme.TEXT_SM} font-medium text-[{trend_color}]')
                if self.trend_label:
                    ui.label(self.trend_label).classes(f'{Theme.TEXT_CAPTION} text-gray-500')

        # Progress bar
        if self.progress is not None:
            with ui.column().classes('w-full gap-1 mt-3'):
                with ui.row().classes('w-full justify-between'):
                    if self.progress_label:
                        ui.label(self.progress_label).classes(f'{Theme.TEXT_CAPTION} text-gray-500')
                    ui.label(f'{int(self.progress * 100)}%').classes(f'{Theme.TEXT_CAPTION} font-medium text-gray-600')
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
            self._table.style('''
                --q-table-header-bg: #F9FAFC;
                --q-table-header-color: #111C2D;
                --q-table-row-hover-bg: #F0F3FF;
            ''')
            # Add custom row slots for actions, status badges, etc.
            for col in self.columns:
                if col['name'] in ('actions', 'status', 'category'):
                    self._table.add_slot(f'body-cell-{col["name"]}', self._make_cell_slot(col['name']))

        # Mobile cards (hidden on desktop)
        self._cards_container = ui.column().classes('lg:hidden w-full gap-3')
        self._cards_container.__enter__()
        if not self.rows:
            ui.label(self.empty_message).classes('text-center text-gray-500 py-8')
        else:
            for row in self.rows:
                with ui.element('div').classes(f'{Theme.CARD_BASE} {Theme.CARD_PADDING}') as card:
                    card.style('border-top: 3px solid transparent; border-image: linear-gradient(90deg, #A33900, #006398) 1;')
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
                    ui.label(self.empty_message).classes('text-center text-gray-500 py-8')
                else:
                    for row in rows:
                        with ui.element('div').classes(f'{Theme.CARD_BASE} {Theme.CARD_PADDING}') as card:
                            card.style('border-top: 3px solid transparent; border-image: linear-gradient(90deg, #A33900, #006398) 1;')
                            self.card_renderer(row, card)