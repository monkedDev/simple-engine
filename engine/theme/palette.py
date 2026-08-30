"""
Palette - Color palette definitions for light and dark themes.
Provides semantic color tokens for consistent UI design.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class Palette:
    """
    Semantic color palette for theming.
    
    Contains 8 core colors following modern design principles:
    - Background colors (primary, secondary)
    - Surface colors for elevated elements
    - Border colors
    - Text colors (primary, secondary)
    - Accent color for interactive elements
    - Error color for destructive actions
    
    Attributes:
        background: Main background color
        background_secondary: Secondary background color
        surface: Surface/elevated element color
        border: Border color
        text_primary: Primary text color
        text_secondary: Secondary text color
        accent: Accent/brand color
        error: Error/destructive action color
    """
    
    background: str
    background_secondary: str
    surface: str
    border: str
    text_primary: str
    text_secondary: str
    accent: str
    error: str
    
    @classmethod
    def dark(cls) -> "Palette":
        """
        Create dark theme palette.
        
        Inspired by Linear, Raycast, and Obsidian dark themes.
        Uses subtle grays with blue accent.
        
        Returns:
            Dark theme Palette instance
        """
        return cls(
            background="#0d0d0e",         # Near black background
            background_secondary="#161618",  # Slightly lighter for surfaces
            surface="#1f1f22",            # Elevated surfaces
            border="#2a2a2e",             # Subtle borders
            text_primary="#e4e4e7",       # Off-white text
            text_secondary="#a1a1aa",     # Muted text
            accent="#3b82f6",             # Blue accent
            error="#ef4444",              # Red error
        )
    
    @classmethod
    def light(cls) -> "Palette":
        """
        Create light theme palette.
        
        Clean, minimal light theme with high contrast.
        
        Returns:
            Light theme Palette instance
        """
        return cls(
            background="#ffffff",         # Pure white background
            background_secondary="#f7f7f8",  # Very light gray
            surface="#ffffff",            # White surfaces
            border="#e4e4e7",             # Light border
            text_primary="#18181b",       # Near black text
            text_secondary="#71717a",     # Muted gray text
            accent="#2563eb",             # Blue accent
            error="#dc2626",              # Red error
        )
    
    def to_css_variables(self) -> str:
        """
        Convert palette to CSS custom properties format.
        
        Returns:
            String containing CSS variable definitions
        """
        return f"""
            --bg-primary: {self.background};
            --bg-secondary: {self.background_secondary};
            --surface: {self.surface};
            --border: {self.border};
            --text-primary: {self.text_primary};
            --text-secondary: {self.text_secondary};
            --accent: {self.accent};
            --error: {self.error};
        """
    
    def to_dict(self) -> Dict[str, str]:
        """
        Convert palette to dictionary format.
        
        Returns:
            Dictionary mapping semantic names to color values
        """
        return {
            "background": self.background,
            "background_secondary": self.background_secondary,
            "surface": self.surface,
            "border": self.border,
            "text_primary": self.text_primary,
            "text_secondary": self.text_secondary,
            "accent": self.accent,
            "error": self.error,
        }
