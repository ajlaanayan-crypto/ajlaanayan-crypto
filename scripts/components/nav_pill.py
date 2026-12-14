"""Frameless executive navigation & connect links with official SVG brand logos."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, wrap_svg


def render_nav_tab(label: str, theme: str = "dark", width: int = 96, delay_s: float = 0.0) -> str:
    """Render a minimal frameless editorial typographic anchor tab (zero pills)."""
    t = THEMES[theme]
    height = 28
    css = f"""
    .lbl {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 600; fill: {t['muted']}; letter-spacing: 1.5px; }}
    @keyframes underlineGlow {{
      0%, 100% {{ opacity: 0.2; }}
      50% {{ opacity: 0.75; }}
    }}
    .bar {{ animation: underlineGlow 4s ease-in-out {delay_s}s infinite; }}
    """
    body = f"""
  <text x="{width / 2}" y="17" text-anchor="middle" class="lbl">{esc(label.upper())}</text>
  <rect class="bar" x="14" y="24" width="{width - 28}" height="1" fill="{t['muted']}" />
    """
    return wrap_svg(width, height, css, body)


def render_cta_button(label: str, icon_key: str, theme: str = "dark", width: int = 136, delay_s: float = 0.0) -> str:
    """Render a frameless official-logo link item without pill borders."""
    t = THEMES[theme]
    height = 32
    css = f"""
    .lbl {{ font-family: {FONT_SANS}; font-size: 13px; font-weight: 600; fill: {t['ink']}; }}
    .arr {{ font-family: {FONT_MONO}; font-size: 12px; fill: {t['muted']}; }}
    @keyframes nudge {{
      0%, 100% {{ opacity: 0.55; transform: translate(0, 0); }}
      50% {{ opacity: 1; transform: translate(2px, -1px); }}
    }}
    .nudge {{ animation: nudge 3s ease-in-out {delay_s}s infinite; }}
    """
    body = f"""
  {render_icon(icon_key, 8, 8, size=16, theme=theme)}
  <text x="32" y="20.5" class="lbl">{esc(label)}</text>
  <text class="arr nudge" x="{width - 10}" y="20.5" text-anchor="end">↗</text>
    """
    return wrap_svg(width, height, css, body)
