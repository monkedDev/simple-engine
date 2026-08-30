"""
Window - Main window class for Engine Framework applications.
Provides a modern window with optional sidebar and content area.
"""

from typing import Optional, Any
from PySide6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QFrame
from PySide6.QtCore import Qt

from .theme.palette import Palette


class Window(QMainWindow):
    """
    Main application window with support for sidebar and content areas.
    
    Features:
        - Optional left sidebar navigation
        - Flexible content area
        - Theme-aware styling
        - Modern clean design
    
    Attributes:
        title (str): Window title
        sidebar: Sidebar widget instance
        content: Central content widget
    """
    
    def __init__(
        self,
        title: str = "Engine Window",
        sidebar: Optional[Any] = None,
        content: Optional[QWidget] = None,
        width: int = 1200,
        height: int = 800,
    ):
        """
        Initialize the main window.
        
        Args:
            title: Window title displayed in title bar
            sidebar: Optional Sidebar widget for navigation
            content: Optional central content widget
            width: Initial window width in pixels
            height: Initial window height in pixels
        """
        super().__init__()
        self.setWindowTitle(title)
        self.setFixedSize(width, height)
        
        self._sidebar = sidebar
        self._content = content
        
        # Create central widget and layout
        central_widget = QFrame()
        central_widget.setObjectName("centralWidget")
        self.setCentralWidget(central_widget)
        
        self._layout = QHBoxLayout(central_widget)
        self._layout.setContentsMargins(0, 0, 0, 0)
        self._layout.setSpacing(0)
        
        # Add sidebar if provided
        if self._sidebar:
            self._layout.addWidget(self._sidebar)
        
        # Add content area
        if self._content:
            self._layout.addWidget(self._content)
        else:
            # Create empty content container
            self._content = QFrame()
            self._content.setObjectName("contentArea")
            self._layout.addWidget(self._content)
        
        # Apply initial styling
        self._apply_base_styles()
    
    def _apply_base_styles(self) -> None:
        """Apply base window styles."""
        self.setStyleSheet("""
            QMainWindow {
                background-color: transparent;
            }
            #centralWidget {
                background-color: var(--bg-primary);
            }
            #contentArea {
                background-color: var(--bg-primary);
            }
        """)
    
    def apply_theme(self, palette: Palette) -> None:
        """
        Apply theme colors to the window.
        
        Args:
            palette: Color palette instance with theme colors
        """
        css_vars = palette.to_css_variables()
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: transparent;
            }}
            #centralWidget {{
                background-color: {palette.background};
            }}
            #contentArea {{
                background-color: {palette.background};
            }}
            {css_vars}
        """)
    
    def set_content(self, widget: QWidget) -> None:
        """
        Replace the content area with a new widget.
        
        Args:
            widget: New content widget to display
        """
        if self._content:
            self._layout.removeWidget(self._content)
            self._content.deleteLater()
        
        self._content = widget
        self._layout.addWidget(widget)
    
    def set_sidebar(self, sidebar: Any) -> None:
        """
        Set or replace the sidebar widget.
        
        Args:
            sidebar: New sidebar widget for navigation
        """
        if self._sidebar:
            self._layout.removeWidget(self._sidebar)
            self._sidebar.deleteLater()
        
        self._sidebar = sidebar
        self._layout.insertWidget(0, sidebar)
