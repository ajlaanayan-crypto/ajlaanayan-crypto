"""Modular dual-theme animated SVG profile components for ajlaanayan-crypto."""

from .abstract_canvas import render_abstract_constellation
from .footer import render_footer
from .game_board import render_game_banner, render_game_cell, render_game_reset
from .hero import render_hero_banner
from .nav_pill import render_cta_button, render_nav_tab
from .project_card import render_project_card
from .stack import render_stack_marquee
from .telemetry import render_telemetry_dashboard
from .terminal import render_terminal_console
from .trophies import render_trophies

__all__ = [
    "render_abstract_constellation",
    "render_cta_button",
    "render_footer",
    "render_game_banner",
    "render_game_cell",
    "render_game_reset",
    "render_hero_banner",
    "render_nav_tab",
    "render_project_card",
    "render_stack_marquee",
    "render_telemetry_dashboard",
    "render_terminal_console",
    "render_trophies",
]
