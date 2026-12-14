"""Modular dual-theme animated SVG profile components for ajlaanayan-crypto."""

from .hero import render_hero_banner
from .nav_pill import render_cta_button, render_nav_tab
from .terminal import render_terminal_console
from .stack import render_stack_marquee
from .project_card import render_project_card
from .telemetry import render_telemetry_dashboard
from .footer import render_footer

__all__ = [
    "render_hero_banner",
    "render_nav_tab",
    "render_cta_button",
    "render_terminal_console",
    "render_stack_marquee",
    "render_project_card",
    "render_telemetry_dashboard",
    "render_footer",
]
