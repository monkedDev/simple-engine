"""
Button - Modern button widget with multiple variants.
Supports primary, secondary, ghost, and danger styles.
"""

from typing import Optional, Callable, Any
from PySide6.QtWidgets import QPushButton, QSizePolicy
from PySide6.QtCore import Signal, QObject


class ButtonSignal(QObject):
    """Signal wrapper for button events."""
    clicked = Signal(object)  # Passes context dict


class Button(QPushButton):
    """
    Modern button widget with semantic variants.
    
    Variants:
        - primary: Accent color, for main actions
        - secondary: Subtle background, for secondary actions
        - ghost: No background, hover only, for tertiary actions
        - danger: Error color, for destructive actions
    
    Features:
        - Click event with context passing
        - Theme-aware styling
        - Smooth hover/pressed states
        - Consistent sizing (4px grid)
    
    Attributes:
        variant (str): Button style variant
        on_click: Callback function for click events
    """
    
    def __init__(
        self,
        text: str = "Button",
        variant: str = "primary",
        on_click: Optional[Callable[[Any], None]] = None,
        icon_path: Optional[str] = None,
    ):
        """
        Initialize button widget.
        
        Args:
            text: Button label text
            variant: Style variant ('primary', 'secondary', 'ghost', 'danger')
            on_click: Callback function called on click
            icon_path: Optional path to icon file
        """
        super().__init__(text)
        self.variant = variant if variant in ("primary", "secondary", "ghost", "danger") else "primary"
        self.on_click = on_click
        self._icon_path = icon_path
        self._context: dict = {}
        
        # Setup signal handler
        self._signal_obj = ButtonSignal()
        self.clicked.connect(self._on_clicked)
        
        # Apply styling
        self._apply_style()
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self.setMinimumHeight(36)
    
    def _apply_style(self) -> None:
        """Apply variant-specific styling using QSS."""
        base_style = """
            QPushButton {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
                font-size: 14px;
                font-weight: 500;
                padding: 8px 16px;
                border-radius: 6px;
                border: 1px solid {border};
                background-color: {bg};
                color: {color};
            }}
            
            QPushButton:hover {{
                background-color: {hover_bg};
                border-color: {hover_border};
            }}
            
            QPushButton:pressed {{
                background-color: {pressed_bg};
            }}
            
            QPushButton:focus {{
                outline: 2px solid {focus};
                outline-offset: 2px;
            }}
            
            QPushButton:disabled {{
                opacity: 0.5;
                cursor: not-allowed;
            }}
        """
        
        # Define colors per variant (will be overridden by theme)
        colors = {
            "primary": {
                "bg": "var(--accent)",
                "color": "#ffffff",
                "border": "var(--accent)",
                "hover_bg": "rgba(59, 130, 246, 0.9)",
                "hover_border": "var(--accent)",
                "pressed_bg": "rgba(59, 130, 246, 0.8)",
                "focus": "var(--accent)",
            },
            "secondary": {
                "bg": "var(--surface)",
                "color": "var(--text-primary)",
                "border": "var(--border)",
                "hover_bg": "var(--bg-secondary)",
                "hover_border": "var(--text-secondary)",
                "pressed_bg": "var(--bg-secondary)",
                "focus": "var(--text-secondary)",
            },
            "ghost": {
                "bg": "transparent",
                "color": "var(--text-primary)",
                "border": "transparent",
                "hover_bg": "var(--surface)",
                "hover_border": "transparent",
                "pressed_bg": "var(--bg-secondary)",
                "focus": "var(--text-secondary)",
            },
            "danger": {
                "bg": "var(--error)",
                "color": "#ffffff",
                "border": "var(--error)",
                "hover_bg": "rgba(239, 68, 68, 0.9)",
                "hover_border": "var(--error)",
                "pressed_bg": "rgba(239, 68, 68, 0.8)",
                "focus": "var(--error)",
            },
        }
        
        c = colors.get(self.variant, colors["primary"])
        
        self.setStyleSheet(base_style.format(**c))
    
    def _on_clicked(self) -> None:
        """Handle click event and call callback with context."""
        if self.on_click:
            self.on_click(self._context)
        self._signal_obj.clicked.emit(self._context)
    
    def set_context(self, **kwargs) -> None:
        """
        Set context data to pass with click events.
        
        Args:
            **kwargs: Key-value pairs to include in context
        """
        self._context.update(kwargs)
    
    def get_context(self) -> dict:
        """
        Get current context data.
        
        Returns:
            Context dictionary
        """
        return self._context.copy()
    
    def set_enabled(self, enabled: bool) -> None:
        """
        Enable or disable the button.
        
        Args:
            enabled: Whether button should be enabled
        """
        self.setEnabled(enabled)
