"""
Application - Main entry point for Engine Framework applications.
Manages application lifecycle, theme switching, and global configuration.
"""
from typing import Optional
from PySide6.QtWidgets import QApplication
from .theme.theme import ThemeManager
from .theme.palette import Palette


class Application:
    def __init__(self, name: str = "Engine App", theme: str = "dark"):
        self._app = QApplication.instance()
        if self._app is None:
            self._app = QApplication([])
        self._app.setApplicationName(name)
        self.name = name
        self._theme = theme if theme in ("light", "dark") else "dark"
        self._main_window = None
        self._theme_manager: Optional[ThemeManager] = None

    @property
    def theme(self) -> str:
        return self._theme

    @property
    def palette(self) -> Palette:
        if self._theme_manager:
            return self._theme_manager.get_palette(self._theme)
        return Palette.dark()

    def set_theme(self, theme: str) -> None:
        if theme not in ("light", "dark"):
            return
        self._theme = theme
        if self._theme_manager and self._app:
            self._theme_manager.apply_theme(theme)

    def toggle_theme(self) -> None:
        new_theme = "light" if self._theme == "dark" else "dark"
        self.set_theme(new_theme)

    def run(self) -> int:
        if self._main_window is not None:
            self._main_window.show()
        return self._app.exec()

    def set_main_window(self, window) -> None:
        self._main_window = window
        if self._app and hasattr(window, 'apply_theme'):
            window.apply_theme(self.palette)

    def quit(self) -> None:
        if self._app:
            self._app.quit()