# Engine Framework

**Modern GUI framework for building professional desktop applications with Python and PySide6.**

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![PySide6](https://img.shields.io/badge/PySide6-6.5+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Features

- 🎨 **Modern Design System** — Inspired by Linear, Raycast, and Obsidian
- 🌓 **Dark & Light Themes** — Switch themes at runtime
- 🧩 **Rich Widget Set** — Button, Card, Input, Sidebar, Toggle, Badge
- 🔌 **Simple Event System** — Pub/sub style callbacks
- 📦 **Ready for Production** — PyInstaller configuration included

---

![Demo](assets/screenshot.png)

## Installation

```bash
# Clone the repository
git clone https://github.com/monkedDev/simple-engine.git
cd simple-app

# Install dependencies
pip install -r requirements.txt
```

### Requirements

- Python 3.11+
- PySide6 6.5+

---

## Quick Start

```python
from engine import Application, Window, Button, Card, Sidebar

class MyApp(Application):
    def __init__(self):
        super().__init__(name="My App", theme="dark")
        
        # Create sidebar navigation
        sidebar = Sidebar(
            items=[("Home", "home"), ("Settings", "settings")],
            on_select=self.on_nav
        )
        
        # Create content card
        card = Card(title="Welcome")
        card.add(Button("Click me", variant="primary", on_click=self.handle_click))
        
        # Setup main window
        window = Window(title="Demo", sidebar=sidebar, content=card)
        self.set_main_window(window)
    
    def on_nav(self, name: str, icon: str):
        print(f"Navigated to: {name}")
    
    def handle_click(self, ctx):
        print("Button clicked!")

if __name__ == "__main__":
    MyApp().run()
```

---

## Running the Demo

```bash
python examples/demo_app.py
```

The demo showcases all widgets, themes, and features of the Engine Framework.

---

## Building .exe with PyInstaller

### Windows

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller build.spec

# Your .exe will be in dist/EngineDemo.exe
```

### macOS

```bash
pip install pyinstaller
pyinstaller build.spec

# Your app will be in dist/EngineDemo.app
```

### Linux

```bash
pip install pyinstaller
pyinstaller build.spec

# Your binary will be in dist/EngineDemo
```

### Custom Icon

To add an application icon, modify `build.spec`:

```python
exe = EXE(
    ...
    icon='path/to/icon.ico',  # Windows
    # or
    icon='path/to/icon.icns',  # macOS
)
```

---

## API Reference

### Core Classes

#### `Application`
Main entry point for your app.

| Method | Description |
|--------|-------------|
| `__init__(name, theme)` | Initialize with app name and theme |
| `run()` | Start the event loop |
| `set_main_window(window)` | Set the main window |
| `set_theme(theme)` | Switch theme ('light'/'dark') |
| `toggle_theme()` | Toggle between themes |

#### `Window`
Main application window.

| Parameter | Description |
|-----------|-------------|
| `title` | Window title |
| `sidebar` | Optional Sidebar widget |
| `content` | Central content widget |
| `width` | Window width (default: 1200) |
| `height` | Window height (default: 800) |

### Widgets

#### `Button`
Clickable button with variants.

```python
Button("Save", variant="primary", on_click=handler)
```

**Variants:** `primary`, `secondary`, `ghost`, `danger`

#### `Card`
Container for grouping content.

```python
card = Card(title="Settings")
card.add(widget)
```

#### `TextInput`
Text input field.

```python
input = TextInput(placeholder="Enter text...", on_change=handler)
value = input.get_value()
```

#### `Label`
Text label with variants.

```python
Label("Hello", variant="primary")  # or "secondary"
```

#### `Sidebar`
Navigation sidebar.

```python
sidebar = Sidebar(
    items=[("Home", "home"), ("Settings", "settings")],
    on_select=lambda name, icon: print(name)
)
```

#### `Toggle`
On/off switch.

```python
toggle = Toggle("Enable feature", checked=True, on_change=handler)
```

#### `Badge`
Status indicator.

```python
Badge("Success", variant="success")
```

**Variants:** `default`, `success`, `warning`, `error`, `info`

---

## Design Principles

### Color Palette

The framework uses a semantic 8-color palette:

| Token | Dark Theme | Light Theme | Usage |
|-------|------------|-------------|-------|
| `background` | #0d0d0e | #ffffff | Main background |
| `background_secondary` | #161618 | #f7f7f8 | Secondary surfaces |
| `surface` | #1f1f22 | #ffffff | Elevated elements |
| `border` | #2a2a2e | #e4e4e7 | Borders and dividers |
| `text_primary` | #e4e4e7 | #18181b | Primary text |
| `text_secondary` | #a1a1aa | #71717a | Muted text |
| `accent` | #3b82f6 | #2563eb | Interactive elements |
| `error` | #ef4444 | #dc2626 | Destructive actions |

### Typography

- **Font Stack:** `-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Inter', sans-serif`
- **Sizes:** 12px (small), 14px (base), 16px (title), 20px (heading), 24px (large)

### Spacing

All spacing follows a **4px grid**: 4, 8, 12, 16, 24, 32 pixels.

### Border Radius

- Inputs/Buttons: 6px
- Cards: 8px
- Badges: 10px (pill shape)
- Maximum: 12px

---

## Project Structure

```
engine/
├── __init__.py          # Package exports
├── app.py               # Application class
├── window.py            # Window class
├── widgets/
│   ├── button.py        # Button widget
│   ├── card.py          # Card container
│   ├── input.py         # TextInput, Label, Toggle
│   ├── sidebar.py       # Sidebar navigation
│   └── badge.py         # Badge component
├── theme/
│   ├── palette.py       # Color palettes
│   └── theme.py         # Theme manager
└── resources/
    └── icons/
        └── engine_logo.svg

examples/
└── demo_app.py          # Demo application

build.spec               # PyInstaller config
requirements.txt         # Dependencies
README.md                # This file
```

---

## License

MIT License — feel free to use in your projects.

---

## SVG Logo

The Engine Framework logo is a minimalist geometric 'E' mark in a rounded square:

```svg
<!-- Saved in engine/resources/icons/engine_logo.svg -->
<svg width="512" height="512" viewBox="0 0 512 512" fill="none">
  <rect x="0" y="0" width="512" height="512" rx="48" fill="#0d0d0e"/>
  <rect x="128" y="128" width="256" height="48" rx="12" fill="#3b82f6"/>
  <rect x="128" y="232" width="192" height="48" rx="12" fill="#3b82f6"/>
  <rect x="128" y="336" width="256" height="48" rx="12" fill="#3b82f6"/>
  <rect x="128" y="128" width="48" height="256" rx="12" fill="#3b82f6"/>
</svg>
```
