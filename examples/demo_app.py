"""
Demo Application - Showcase of Engine Framework capabilities.
Displays all widgets and features in a working example.
"""

import sys
from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QScrollArea, QFrame
from PySide6.QtCore import Qt

from engine import Application, Window, Button, Card, Sidebar, TextInput, Label, Toggle, Badge


class DemoContent(QWidget):
    """Main content area showcasing all widgets."""
    
    def __init__(self, app: Application):
        super().__init__()
        self.app = app
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        # Create scrollable area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.NoFrame)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(24)
        
        # Header section
        header_card = Card(title="Engine Framework Demo")
        header_card.add(Label("Welcome to the Engine Framework showcase. This demo displays all available widgets and their variants.", variant="secondary"))
        
        theme_toggle = Toggle("Toggle Dark/Light Theme", checked=(app.theme == "dark"), on_change=lambda x: app.toggle_theme())
        header_card.add(theme_toggle)
        content_layout.addWidget(header_card)
        
        # Buttons section
        buttons_card = Card(title="Button Variants")
        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(12)
        
        btn_primary = Button("Primary", variant="primary", on_click=lambda ctx: print("Primary clicked"))
        btn_secondary = Button("Secondary", variant="secondary", on_click=lambda ctx: print("Secondary clicked"))
        btn_ghost = Button("Ghost", variant="ghost", on_click=lambda ctx: print("Ghost clicked"))
        btn_danger = Button("Danger", variant="danger", on_click=lambda ctx: print("Danger clicked"))
        
        btn_layout.addWidget(btn_primary)
        btn_layout.addWidget(btn_secondary)
        btn_layout.addWidget(btn_ghost)
        btn_layout.addWidget(btn_danger)
        
        btn_container = QWidget()
        btn_container.setLayout(btn_layout)
        buttons_card.add(btn_container)
        content_layout.addWidget(buttons_card)
        
        # Input section
        input_card = Card(title="Input Fields")
        
        self.input_field = TextInput(placeholder="Type something here...", on_change=lambda text: print(f"Input changed: {text}"))
        input_card.add(self.input_field)
        
        input_card.add(Label("", variant="secondary"))  # spacer
        
        save_btn = Button("Save", variant="primary", on_click=lambda ctx: print("Save clicked"))
        input_card.add(save_btn)
        content_layout.addWidget(input_card)
        
        # Badges section
        badges_card = Card(title="Badge Components")
        badge_layout = QHBoxLayout()
        badge_layout.setSpacing(12)
        
        badge_default = Badge("Default", variant="default")
        badge_success = Badge("Success", variant="success")
        badge_warning = Badge("Warning", variant="warning")
        badge_error = Badge("Error", variant="error")
        badge_info = Badge("Info", variant="info")
        
        badge_layout.addWidget(badge_default)
        badge_layout.addWidget(badge_success)
        badge_layout.addWidget(badge_warning)
        badge_layout.addWidget(badge_error)
        badge_layout.addWidget(badge_info)
        
        badge_container = QWidget()
        badge_container.setLayout(badge_layout)
        badges_card.add(badge_container)
        content_layout.addWidget(badges_card)
        
        # Toggles section
        toggles_card = Card(title="Toggle Switches")
        
        toggle1 = Toggle("Enable notifications", checked=True, on_change=lambda x: print(f"Notifications: {'on' if x else 'off'}"))
        toggle2 = Toggle("Auto-save enabled", checked=False, on_change=lambda x: print(f"Auto-save: {'on' if x else 'off'}"))
        toggle3 = Toggle("Dark mode sync", checked=True, on_change=lambda x: print(f"Sync: {'on' if x else 'off'}"))
        
        toggles_card.add(toggle1)
        toggles_card.add(toggle2)
        toggles_card.add(toggle3)
        content_layout.addWidget(toggles_card)
        
        # API Example section
        api_card = Card(title="API Usage Example")
        api_card.add(Label("The Engine Framework provides a clean, intuitive API:", variant="secondary"))
        
        code_label = Label("""
from engine import Application, Window, Button, Card, Sidebar

class MyApp(Application):
    def __init__(self):
        super().__init__(name="My App", theme="dark")
        
        sidebar = Sidebar(items=[("Home", "home"), ("Settings", "settings")])
        card = Card(title="Hello")
        card.add(Button("Click me", on_click=self.handle_click))
        
        window = Window(title="Demo", sidebar=sidebar, content=card)
        self.set_main_window(window)
    
    def handle_click(self, ctx):
        print("Button clicked!")

if __name__ == "__main__":
    MyApp().run()
        """, variant="primary")
        code_label.setStyleSheet("""
            QLabel {
                font-family: 'SF Mono', 'Fira Code', 'Consolas', monospace;
                font-size: 12px;
                background-color: var(--bg-secondary);
                padding: 16px;
                border-radius: 6px;
                border: 1px solid var(--border);
                color: var(--accent);
            }
        """)
        api_card.add(code_label)
        content_layout.addWidget(api_card)
        
        # Add stretch at end
        content_layout.addStretch()
        
        scroll.setWidget(content_widget)
        layout.addWidget(scroll)


class DemoApp(Application):
    """Demonstration application showing Engine Framework features."""
    
    def __init__(self):
        super().__init__(name="Engine Framework Demo", theme="dark")
    
    def on_nav(self, name: str, icon: str):
        """Handle sidebar navigation."""
        print(f"Navigated to: {name} ({icon})")
    
    def save_data(self, ctx):
        """Handle save button click."""
        print("Data saved successfully!")
    
    def run_demo(self):
        """Setup and run the demo application."""
        # Create sidebar
        sidebar = Sidebar(
            items=[
                ("Dashboard", "home"),
                ("Projects", "folder"),
                ("Analytics", "chart"),
                ("Settings", "settings"),
            ],
            on_select=self.on_nav,
        )
        
        # Create main content
        content = DemoContent(self)
        
        # Create main window
        window = Window(
            title="Engine Framework Demo",
            sidebar=sidebar,
            content=content,
            width=1280,
            height=900,
        )
        
        self.set_main_window(window)
        return self.run()


if __name__ == "__main__":
    DemoApp().run_demo()
