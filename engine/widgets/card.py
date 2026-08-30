"""
Card - Container widget for grouping related content.
Provides elevated surface with optional header and padding.
"""

from typing import Optional, Any, List
from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QWidget
from PySide6.QtCore import Qt


class Card(QFrame):
    """
    Card container for grouping related UI elements.
    
    Features:
        - Optional title header
        - Consistent padding (16px/24px)
        - Subtle border and background
        - Flexible content area
    
    Attributes:
        title (str): Optional card title
        _layout: Internal vertical layout
    """
    
    def __init__(self, title: Optional[str] = None, parent: Optional[QWidget] = None):
        """
        Initialize card widget.
        
        Args:
            title: Optional title displayed in card header
            parent: Parent widget
        """
        super().__init__(parent)
        self.setObjectName("card")
        self.title = title
        
        # Setup layout
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(24, 24, 24, 24)
        self._layout.setSpacing(16)
        
        # Add title if provided
        if self.title:
            self._title_label = QLabel(self.title)
            self._title_label.setObjectName("cardTitle")
            self._title_label.setStyleSheet("""
                QLabel#cardTitle {
                    font-size: 16px;
                    font-weight: 600;
                    color: var(--text-primary);
                    padding-bottom: 8px;
                    border-bottom: 1px solid var(--border);
                    margin-bottom: 8px;
                }
            """)
            self._layout.addWidget(self._title_label)
        
        # Apply base card styling
        self._apply_style()
    
    def _apply_style(self) -> None:
        """Apply card container styling."""
        self.setStyleSheet("""
            QFrame#card {
                background-color: var(--surface);
                border: 1px solid var(--border);
                border-radius: 8px;
            }
        """)
    
    def add(self, widget: Any) -> None:
        """
        Add a widget to the card content area.
        
        Args:
            widget: Widget to add (Button, TextInput, Label, etc.)
        """
        if isinstance(widget, QWidget):
            self._layout.addWidget(widget)
    
    def remove(self, widget: Any) -> None:
        """
        Remove a widget from the card.
        
        Args:
            widget: Widget to remove
        """
        if isinstance(widget, QWidget):
            self._layout.removeWidget(widget)
            widget.deleteLater()
    
    def clear(self) -> None:
        """Remove all widgets from the card."""
        while self._layout.count():
            item = self._layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
    
    def set_title(self, title: str) -> None:
        """
        Set or update card title.
        
        Args:
            title: New title text
        """
        if not hasattr(self, '_title_label'):
            self._title_label = QLabel(title)
            self._title_label.setObjectName("cardTitle")
            self._title_label.setStyleSheet("""
                QLabel#cardTitle {
                    font-size: 16px;
                    font-weight: 600;
                    color: var(--text-primary);
                    padding-bottom: 8px;
                    border-bottom: 1px solid var(--border);
                    margin-bottom: 8px;
                }
            """)
            self._layout.insertWidget(0, self._title_label)
        else:
            self._title_label.setText(title)
        self.title = title
    
    def get_content_widgets(self) -> List[QWidget]:
        """
        Get list of all widgets in the card.
        
        Returns:
            List of contained QWidget instances
        """
        widgets = []
        for i in range(self._layout.count()):
            item = self._layout.itemAt(i)
            if item and item.widget():
                widgets.append(item.widget())
        return widgets
