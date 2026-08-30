"""
Sidebar - Navigation sidebar widget.
Provides vertical navigation with icon support.
"""

from typing import List, Tuple, Optional, Callable, Any
from PySide6.QtWidgets import QFrame, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from PySide6.QtCore import Signal, QObject, Qt


class SidebarSignal(QObject):
    """Signal wrapper for sidebar events."""
    select = Signal(str, str)  # Emits (item_name, item_icon)


class Sidebar(QFrame):
    """
    Navigation sidebar with list-based menu.
    
    Features:
        - Icon + text items
        - Selection highlighting
        - Click event with item data
        - Theme-aware styling
    
    Attributes:
        items: List of (name, icon) tuples
        on_select: Callback function for item selection
    """
    
    def __init__(
        self,
        items: List[Tuple[str, str]] = None,
        on_select: Optional[Callable[[str, str], None]] = None,
        width: int = 240,
        parent: Optional[Any] = None,
    ):
        """
        Initialize sidebar widget.
        
        Args:
            items: List of (name, icon_key) tuples for navigation items
            on_select: Callback function called when item is selected
            width: Sidebar width in pixels
            parent: Parent widget
        """
        super().__init__(parent)
        self.setObjectName("sidebar")
        self.items = items or []
        self.on_select = on_select
        self._width = width
        
        # Setup signal handler
        self._signal_obj = SidebarSignal()
        
        # Fixed width
        self.setMinimumWidth(width)
        self.setMaximumWidth(width)
        
        # Setup layout
        self._layout = QVBoxLayout(self)
        self._layout.setContentsMargins(12, 16, 12, 16)
        self._layout.setSpacing(4)
        
        # Create list widget
        self._list = QListWidget()
        self._list.setObjectName("sidebarList")
        self._list.setFrameShape(QListWidget.NoFrame)
        self._list.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self._list.currentRowChanged.connect(self._on_item_selected)
        
        self._layout.addWidget(self._list)
        
        # Apply styling
        self._apply_style()
        
        # Populate items
        self._populate_items()
    
    def _apply_style(self) -> None:
        """Apply sidebar styling."""
        self.setStyleSheet("""
            QFrame#sidebar {
                background-color: var(--bg-secondary);
                border-right: 1px solid var(--border);
            }
            
            QListWidget#sidebarList {
                background-color: transparent;
                border: none;
                outline: none;
                padding: 0;
            }
            
            QListWidget#sidebarList::item {
                padding: 10px 12px;
                border-radius: 6px;
                margin: 2px 4px;
                color: var(--text-secondary);
                font-size: 14px;
                font-weight: 500;
            }
            
            QListWidget#sidebarList::item:hover {
                background-color: var(--surface);
                color: var(--text-primary);
            }
            
            QListWidget#sidebarList::item:selected {
                background-color: var(--accent);
                color: #ffffff;
            }
        """)
    
    def _populate_items(self) -> None:
        """Populate list with navigation items."""
        self._list.clear()
        for name, icon in self.items:
            item = QListWidgetItem(name)
            item.setData(Qt.UserRole, (name, icon))
            self._list.addItem(item)
    
    def _on_item_selected(self, index: int) -> None:
        """Handle item selection event."""
        if index < 0:
            return
        
        item = self._list.item(index)
        if item:
            name, icon = item.data(Qt.UserRole)
            if self.on_select:
                self.on_select(name, icon)
            self._signal_obj.select.emit(name, icon)
    
    def add_item(self, name: str, icon: str) -> None:
        """
        Add a new navigation item.
        
        Args:
            name: Display name for the item
            icon: Icon key/name for the item
        """
        self.items.append((name, icon))
        item = QListWidgetItem(name)
        item.setData(Qt.UserRole, (name, icon))
        self._list.addItem(item)
    
    def remove_item(self, name: str) -> None:
        """
        Remove navigation item by name.
        
        Args:
            name: Name of item to remove
        """
        self.items = [(n, i) for n, i in self.items if n != name]
        for i in range(self._list.count()):
            item = self._list.item(i)
            if item and item.data(Qt.UserRole)[0] == name:
                self._list.takeItem(i)
                break
    
    def set_selected(self, name: str) -> None:
        """
        Programmatically select an item.
        
        Args:
            name: Name of item to select
        """
        for i in range(self._list.count()):
            item = self._list.item(i)
            if item and item.data(Qt.UserRole)[0] == name:
                self._list.setCurrentRow(i)
                break
    
    def get_selected(self) -> Optional[Tuple[str, str]]:
        """
        Get currently selected item.
        
        Returns:
            Tuple of (name, icon) or None if no selection
        """
        item = self._list.currentItem()
        if item:
            return item.data(Qt.UserRole)
        return None
    
    def clear_items(self) -> None:
        """Remove all navigation items."""
        self.items = []
        self._list.clear()
