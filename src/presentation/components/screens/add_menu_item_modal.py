"""
Add Menu Item Modal (UC14)
==========================

Matches figma/screens/add-menu-item-modal.html:
- 520px max-width modal
- 5px top border in brand primary
- Form with: Item Name, Category, Price, Description, Image Upload
- Availability toggle
- Cancel and Add buttons
"""

from collections.abc import Callable

from nicegui import ui

from ..base_components import FormField
from ..theme import Theme
from ..uc14_components import ModalBase


class AddMenuItemModal:
    """
    Add Menu Item Modal component.

    Usage:
        AddMenuItemModal(
            on_add=handle_add,
            on_close=handle_close
        )
    """

    def __init__(
        self,
        on_add: Callable | None = None,
        on_close: Callable | None = None,
        classes: str = '',
    ):
        self.on_add = on_add
        self.on_close = on_close
        self.classes = classes
        self._modal: ModalBase | None = None
        self._form_fields: dict[str, FormField] = {}
        self._available = True
        self._image_preview: ui.element | None = None

    def __enter__(self):
        self._modal = ModalBase(
            title='Add Menu Item',
            subtitle='Add a new item to your virtual brand menu',
            max_width='520px',
            top_border_color=Theme.PRIMARY,
            on_close=self.on_close,
            classes=self.classes,
        )
        self._modal.__enter__()

        with self._modal.content, \
             ui.column().classes('w-full gap-4'):
            # Item Name
                self._form_fields['name'] = FormField(
                    label='Item Name',
                    placeholder='Enter item name',
                    required=True,
                )
                self._form_fields['name'].__enter__()

                # Category
                self._form_fields['category'] = FormField(
                    label='Category',
                    placeholder='Select category',
                    required=True,
                )
                self._form_fields['category'].__exit__(None, None, None)
                with ui.column().classes('w-full gap-1.5'):
                    ui.label('Category *').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                    self._category_select = ui.select(
                        options=['Appetizers', 'Main Courses', 'Desserts', 'Beverages', 'Sides', 'Combos'],
                        with_input=True,
                    ).props('dense outlined square').classes(
                        f'{Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-4 py-2.5 text-sm bg-white'
                    )

                # Price
                with ui.row().classes('w-full gap-4'):
                    with ui.column().classes('flex-1 gap-1.5'):
                        ui.label('Price (VND) *').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                        self._price_input = ui.input(
                            placeholder='0',
                            validation={'Must be a number': lambda v: v.isdigit() or v == ''}
                        ).props('type=number dense outlined square').classes(
                            f'{Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-4 py-2.5 text-sm bg-white {Theme.TEXT_MONO}'
                        )

                    with ui.column().classes('flex-1 gap-1.5'):
                        ui.label('Original Price (VND)').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                        self._original_price_input = ui.input(
                            placeholder='0 (optional)'
                        ).props('type=number dense outlined square').classes(
                            f'{Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-4 py-2.5 text-sm bg-white {Theme.TEXT_MONO}'
                        )

                # Description
                self._form_fields['description'] = FormField(
                    label='Description',
                    placeholder='Describe the menu item',
                    required=False,
                )
                self._form_fields['description'].__exit__(None, None, None)
                with ui.column().classes('w-full gap-1.5'):
                    ui.label('Description').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                    self._description_textarea = ui.textarea(placeholder='Describe the menu item').props(
                        'dense outlined square rows=3'
                    ).classes(
                        f'{Theme.INPUT_BASE} {Theme.INPUT_FOCUS} px-4 py-2.5 text-sm bg-white'
                    )

                # Image Upload
                ui.label('Item Image').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                with ui.element('div').classes(
                    f'w-full p-4 rounded-[10px] border-2 border-dashed border-[{Theme.BORDER_MEDIUM}] bg-[{Theme.SUBTLE_BG}] text-center'
                ):
                    ui.icon('cloud_upload', size='xl').classes(f'text-[{Theme.TEXT_MUTED}] mb-2')
                    ui.label('Drag & drop or click to upload').classes(f'{Theme.TEXT_BODY_SM} text-[{Theme.TEXT_SECONDARY}]')
                    ui.label('PNG, JPG up to 2MB').classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}] mt-1')
                    ui.upload(
                        label='Choose File',
                        on_upload=lambda e: self._handle_image_upload(e),
                        auto_upload=True,
                    ).props('accept=.png,.jpg,.jpeg').classes('mt-2')

                # Image preview
                self._image_preview = ui.element('div').classes('w-full mt-2')

                # Availability Toggle
                with ui.row().classes('w-full items-center justify-between'):
                    with ui.column().classes('gap-0.5'):
                        ui.label('Availability').classes(f'{Theme.TEXT_BODY_SM} font-extrabold text-[{Theme.TEXT_SECONDARY}]')
                        ui.label('Show item on menu').classes(f'{Theme.TEXT_CAPTION} text-[{Theme.TEXT_MUTED}]')

                    self._available_switch = ui.switch('Available', value=True).props('color=primary').classes('')

                # Action buttons
                with ui.row().classes('w-full justify-end gap-3 mt-4'):
                    ui.button(
                        'Cancel',
                        on_click=lambda: (self.on_close() if self.on_close else None, self._modal.close() if self._modal else None)
                    ).classes(Theme.get_button_classes('outline', 'md', False))
                    ui.button(
                        'Add Item',
                        on_click=lambda: self.on_add(self._get_form_data()) if self.on_add else None,
                        icon='add'
                    ).classes(Theme.get_button_classes('primary', 'md', False))

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        for field in self._form_fields.values():
            field.__exit__(exc_type, exc_val, exc_tb)
        if self._modal:
            self._modal.__exit__(exc_type, exc_val, exc_tb)

    def open(self):
        if self._modal:
            self._modal.open()

    def close(self):
        if self._modal:
            self._modal.close()

    def _handle_image_upload(self, e):
        """Handle image file upload."""
        if self._image_preview:
            self._image_preview.clear()
            with self._image_preview:
                ui.image(e.content).classes('w-20 h-20 rounded-[10px] mx-auto')

    def _get_form_data(self) -> dict:
        return {
            'name': self._form_fields['name'].input.value if self._form_fields['name'].input else '',
            'category': self._category_select.value if hasattr(self, '_category_select') else '',
            'price': int(self._price_input.value) if self._price_input.value else 0,
            'original_price': int(self._original_price_input.value) if self._original_price_input.value else None,
            'description': self._description_textarea.value if hasattr(self, '_description_textarea') else '',
            'available': self._available_switch.value,
        }