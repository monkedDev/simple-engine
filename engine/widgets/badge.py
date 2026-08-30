"""
Badge - Small status indicator component.
Provides colored labels for status, counts, and tags.
"""

from typing import Optional
from PySide6.QtWidgets import QLabel, QWidget
from PySide6.QtCore import Qt


class Badge(QLabel):
    """
    Badge component for displaying status indicators.
    
    Variants:
        - default: Gray background
        - success: Green background
        - warning: Yellow/amber background
        - error: Red background
        - info: Blue background
    
    Features:
        - Small, compact sizing
        - Rounded pill shape
        - Theme-aware colors
    
    Attributes:
        variant (str): Badge color variant
    """
    
    def __init__(
        self,
        text: str = "",
        variant: str = "default",
        parent: Optional[QWidget] = None,
    ):
        """
        Initialize badge widget.
        
        Args:
            text: Badge text content
            variant: Color variant ('default', 'success', 'warning', 'error', 'info')
            parent: Parent widget
        """
        super().__init__(text, parent)
        self.variant = variant if variant in ("default", "success", "warning", "error", "info") else "default"
        self.setAlignment(Qt.AlignCenter)
        self._apply_style()
        self.setMinimumHeight(20)
    
    def _apply_style(self) -> None:
        """Apply variant-specific styling."""
        styles = {
            "default": {
                "bg": "var(--surface)",
                "color": "var(--text-primary)",
                "border": "var(--border)",
            },
            "success": {
                "bg": "#16a34a",
                "color": "#ffffff",
                "border": "#15803d",
            },
            "warning": {
                "bg": "#d97706",
                "color": "#ffffff",
                "border": "#b45309",
            },
            "error": {
                "bg": "var(--error)",
                "color": "#ffffff",
                "border": "#dc2626",
            },
            "info": {
                "bg": "var(--accent)",
                "color": "#ffffff",
                "border": "#2563eb",
            },
        }
        
        s = styles.get(self.variant, styles["default"])
        
        self.setStyleSheet(f"""
            QLabel {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
                font-size: 12px;
                font-weight: 500;
                padding: 2px 8px;
                border-radius: 10px;
                background-color: {s['bg']};
                color: {s['color']};
                border: 1px solid {s['border']};
            }}
        """)
    
    def set_text(self, text: str) -> None:
        """
        Update badge text.
        
        Args:
            text: New text content
        """
        self.setText(text)
    
    def get_text(self) -> str:
        """
        Get current badge text.
        
        Returns:
            Current text content
        """
        return self.text()
    
    def set_variant(self, variant: str) -> None:
        """
        Change badge color variant.
        
        Args:
            variant: New variant name
        """
        self.variant = variant if variant in ("default", "success", "warning", "error", "info") else "default"
        self._apply_style()
