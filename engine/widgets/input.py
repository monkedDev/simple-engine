"""
Input - Text input and label widgets.
Provides TextInput, Label, and Toggle components.
"""

from typing import Optional, Callable, Any
from PySide6.QtWidgets import QLineEdit, QLabel, QCheckBox, QWidget, QHBoxLayout
from PySide6.QtCore import Qt, Signal, QObject


class InputSignal(QObject):
    """Signal wrapper for input events."""
    changed = Signal(str)  # Emits current text value


class TextInput(QLineEdit):
    """
    Modern text input field with placeholder support.
    
    Features:
        - Placeholder text
        - Change event with value passing
        - Theme-aware styling
        - Focus states
    
    Attributes:
        placeholder (str): Placeholder text
        on_change: Callback function for text changes
    """
    
    def __init__(
        self,
        placeholder: str = "",
        on_change: Optional[Callable[[str], None]] = None,
        parent: Optional[QWidget] = None,
    ):
        """
        Initialize text input widget.
        
        Args:
            placeholder: Placeholder text shown when empty
            on_change: Callback function called on text change
            parent: Parent widget
        """
        super().__init__(parent)
        self.setPlaceholderText(placeholder)
        self.on_change = on_change
        
        # Setup signal handler
        self._signal_obj = InputSignal()
        self.textChanged.connect(self._on_text_changed)
        
        # Apply styling
        self._apply_style()
        self.setMinimumHeight(36)
    
    def _apply_style(self) -> None:
        """Apply input field styling."""
        self.setStyleSheet("""
            QLineEdit {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
                font-size: 14px;
                padding: 8px 12px;
                border-radius: 6px;
                border: 1px solid var(--border);
                background-color: var(--bg-secondary);
                color: var(--text-primary);
                selection-background-color: var(--accent);
            }
            
            QLineEdit:focus {
                border-color: var(--accent);
                outline: none;
            }
            
            QLineEdit::placeholder {
                color: var(--text-secondary);
            }
            
            QLineEdit:disabled {
                opacity: 0.5;
                cursor: not-allowed;
            }
        """)
    
    def _on_text_changed(self, text: str) -> None:
        """Handle text change event."""
        if self.on_change:
            self.on_change(text)
        self._signal_obj.changed.emit(text)
    
    def get_value(self) -> str:
        """
        Get current input value.
        
        Returns:
            Current text content
        """
        return self.text()
    
    def set_value(self, value: str) -> None:
        """
        Set input value programmatically.
        
        Args:
            value: New text value
        """
        self.setText(value)
    
    def clear(self) -> None:
        """Clear the input field."""
        self.clear()


class Label(QLabel):
    """
    Text label with variant support.
    
    Variants:
        - primary: Default text color
        - secondary: Muted text color
    
    Attributes:
        variant (str): Text style variant
    """
    
    def __init__(
        self,
        text: str = "",
        variant: str = "primary",
        parent: Optional[QWidget] = None,
    ):
        """
        Initialize label widget.
        
        Args:
            text: Label text content
            variant: Style variant ('primary' or 'secondary')
            parent: Parent widget
        """
        super().__init__(text, parent)
        self.variant = variant if variant in ("primary", "secondary") else "primary"
        self._apply_style()
    
    def _apply_style(self) -> None:
        """Apply variant-specific styling."""
        color_var = "var(--text-secondary)" if self.variant == "secondary" else "var(--text-primary)"
        self.setStyleSheet(f"""
            QLabel {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
                font-size: 14px;
                color: {color_var};
                background: transparent;
                padding: 4px 0;
            }}
        """)
    
    def set_text(self, text: str) -> None:
        """
        Update label text.
        
        Args:
            text: New text content
        """
        self.setText(text)
    
    def get_text(self) -> str:
        """
        Get current label text.
        
        Returns:
            Current text content
        """
        return self.text()


class Toggle(QCheckBox):
    """
    Toggle switch component.
    
    Features:
        - On/off state
        - Change event with state
        - Theme-aware styling
    
    Attributes:
        on_change: Callback function for state changes
    """
    
    def __init__(
        self,
        text: str = "",
        checked: bool = False,
        on_change: Optional[Callable[[bool], None]] = None,
        parent: Optional[QWidget] = None,
    ):
        """
        Initialize toggle widget.
        
        Args:
            text: Optional label text next to toggle
            checked: Initial checked state
            on_change: Callback function called on state change
            parent: Parent widget
        """
        super().__init__(text, parent)
        self.setChecked(checked)
        self.on_change = on_change
        
        # Setup signal handler
        self.stateChanged.connect(self._on_state_changed)
        
        # Apply styling
        self._apply_style()
    
    def _apply_style(self) -> None:
        """Apply toggle styling."""
        self.setStyleSheet("""
            QCheckBox {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif;
                font-size: 14px;
                color: var(--text-primary);
                spacing: 8px;
            }
            
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border-radius: 4px;
                border: 1px solid var(--border);
                background-color: var(--bg-secondary);
            }
            
            QCheckBox::indicator:checked {
                background-color: var(--accent);
                border-color: var(--accent);
            }
            
            QCheckBox::indicator:hover {
                border-color: var(--text-secondary);
            }
        """)
    
    def _on_state_changed(self, state: int) -> None:
        """Handle state change event."""
        is_checked = state == Qt.Checked
        if self.on_change:
            self.on_change(is_checked)
    
    def is_checked(self) -> bool:
        """
        Get current toggle state.
        
        Returns:
            True if checked, False otherwise
        """
        return self.isChecked()
    
    def set_checked(self, checked: bool) -> None:
        """
        Set toggle state programmatically.
        
        Args:
            checked: New checked state
        """
        self.setChecked(checked)
