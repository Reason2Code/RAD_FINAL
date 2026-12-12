"""Decorative background elements for visual interest."""
from nicegui import ui
from ..theme import Theme


class DecorativeBackdrop:
    """
    Decorative background elements for visual interest.

    Usage:
        with DecorativeBackdrop(variant='hero'):
            ...
        # or
        DecorativeBackdrop.create(variant='hero')
    """

    def __init__(
        self,
        variant: str = 'hero',
        classes: str = '',
    ):
        self.variant = variant
        self.classes = classes

    @classmethod
    def create(cls, variant: str = 'hero', classes: str = '') -> 'DecorativeBackdrop':
        """Create and enter the decorative backdrop context."""
        instance = cls(variant=variant, classes=classes)
        instance.__enter__()
        return instance

    def __enter__(self):
        if self.variant == 'hero':
            # Hero gradient backdrop
            ui.element('div').classes(
                f'fixed inset-0 -z-10 {self.classes}'
            ).style(f'background: {Theme.GRADIENT_HERO};')

            # Decorative circles
            ui.element('div').classes('fixed top-20 right-10 -z-10').style('''
                width: 300px;
                height: 300px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(184, 68, 5, 0.15) 0%, transparent 70%);
            ''')
            ui.element('div').classes('fixed bottom-20 left-10 -z-10').style('''
                width: 200px;
                height: 200px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(12, 88, 156, 0.15) 0%, transparent 70%);
            ''')

        elif self.variant == 'registration':
            # Registration page backdrop
            ui.element('div').classes(
                f'fixed inset-0 -z-10 {self.classes}'
            ).style(f'background: {Theme.GRADIENT_HERO};')

            ui.element('div').classes('fixed top-1/4 right-0 -z-10').style('''
                width: 400px;
                height: 400px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(184, 68, 5, 0.12) 0%, transparent 70%);
                transform: translate(30%, -20%);
            ''')
            ui.element('div').classes('fixed bottom-1/4 left-0 -z-10').style('''
                width: 300px;
                height: 300px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(12, 88, 156, 0.12) 0%, transparent 70%);
                transform: translate(-30%, 20%);
            ''')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass
