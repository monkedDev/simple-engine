"""
Theme - Theme management system for Engine Framework.
Handles theme application and stylesheet generation.
"""

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QObject

from .palette import Palette


class ThemeManager(QObject):
    """
    Manages application themes and stylesheets.
    
    Responsible for:
        - Applying light/dark themes to the application
        - Generating QSS stylesheets from palettes
        - Managing global theme state
    
    Attributes:
        _app: Reference to QApplication instance
        _current_palette: Currently active color palette
    """
    
    def __init__(self, app: QApplication):
        """
        Initialize theme manager.
        
        Args:
            app: QApplication instance to manage themes for
        """
        super().__init__()
        self._app = app
        self._current_palette: Palette = Palette.dark()
    
    def get_palette(self, theme: str) -> Palette:
        """
        Get palette for specified theme.
        
        Args:
            theme: Theme name ('light' or 'dark')
            
        Returns:
            Palette instance for the specified theme
        """
        if theme == "light":
            return Palette.light()
        return Palette.dark()
    
    def apply_theme(self, theme: str) -> None:
        """
        Apply theme to the entire application.
        
        Args:
            theme: Theme name to apply ('light' or 'dark')
        """
        self._current_palette = self.get_palette(theme)
        stylesheet = self._generate_stylesheet()
        self._app.setStyleSheet(stylesheet)
    
    def _generate_stylesheet(self) -> str:
        """
        Generate complete application stylesheet.
        
        Creates QSS stylesheet with modern design principles:
            - System font stack (Inter, Segoe UI, SF Pro)
            - 4px grid-based spacing
            - Subtle borders and transitions
            - No harsh shadows or gradients
        
        Returns:
            Complete QSS stylesheet string
        """
        p = self._current_palette
        
        return f"""
            /* CSS Variables simulation via property patterns */
            * {{
                --bg-primary: {p.background};
                --bg-secondary: {p.background_secondary};
                --surface: {p.surface};
                --border: {p.border};
                --text-primary: {p.text_primary};
                --text-secondary: {p.text_secondary};
                --accent: {p.accent};
                --error: {p.error};
            }}
            
            /* Global Typography */
            QWidget {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', 'Roboto', sans-serif;
                font-size: 14px;
                color: {p.text_primary};
                background-color: {p.background};
            }}
            
            QLabel {{
                color: {p.text_primary};
                background: transparent;
            }}
            
            QLabel[variant="secondary"] {{
                color: {p.text_secondary};
            }}
            
            /* Buttons handled by Button widget */
            
            /* Input fields */
            QLineEdit, QTextEdit {{
                background-color: {p.background_secondary};
                border: 1px solid {p.border};
                border-radius: 6px;
                padding: 8px 12px;
                color: {p.text_primary};
                selection-background-color: {p.accent};
            }}
            
            QLineEdit:focus, QTextEdit:focus {{
                border-color: {p.accent};
            }}
            
            QLineEdit::placeholder {{
                color: {p.text_secondary};
            }}
            
            /* Cards and containers */
            QFrame#card, QFrame#contentArea, QFrame#centralWidget {{
                background-color: {p.background};
                border: none;
            }}
            
            QFrame#surface {{
                background-color: {p.surface};
                border: 1px solid {p.border};
                border-radius: 8px;
            }}
            
            /* Scrollbars - minimal styling */
            QScrollBar:vertical {{
                background: {p.background_secondary};
                width: 8px;
                border-radius: 4px;
            }}
            
            QScrollBar::handle:vertical {{
                background: {p.border};
                border-radius: 4px;
                min-height: 20px;
            }}
            
            QScrollBar::handle:vertical:hover {{
                background: {p.text_secondary};
            }}
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
            
            QScrollBar:horizontal {{
                background: {p.background_secondary};
                height: 8px;
                border-radius: 4px;
            }}
            
            QScrollBar::handle:horizontal {{
                background: {p.border};
                border-radius: 4px;
                min-width: 20px;
            }}
            
            QScrollBar::handle:horizontal:hover {{
                background: {p.text_secondary};
            }}
            
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
                width: 0px;
            }}
            
            /* Sidebar specific */
            QFrame#sidebar {{
                background-color: {p.background_secondary};
                border-right: 1px solid {p.border};
            }}
            
            /* List items */
            QListWidget {{
                background-color: transparent;
                border: none;
                outline: none;
            }}
            
            QListWidget::item {{
                padding: 8px 12px;
                border-radius: 6px;
                margin: 2px 4px;
                color: {p.text_secondary};
            }}
            
            QListWidget::item:hover {{
                background-color: {p.surface};
                color: {p.text_primary};
            }}
            
            QListWidget::item:selected {{
                background-color: {p.accent};
                color: #ffffff;
            }}
        """
    
    def get_current_palette(self) -> Palette:
        """
        Get currently active palette.
        
        Returns:
            Current Palette instance
        """
        return self._current_palette
