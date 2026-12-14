"""Minimal architectural navigation tabs & official-logo CTA buttons (no pill dots)."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, wrap_svg


def render_nav_tab(label: str, theme: str = "dark", width: int = 112, delay_s: float = 0.0) -> str:
    """Render a minimal rectangular architectural navigation tab (no colored dots)."""
    t = THEMES[theme]
    height = 34
    css = f"""
    .lbl {{ font-family: {FONT_MONO}; font-size: 11.5px; font-weight: 600; fill: {t['ink_2']}; letter-spacing: 1.1px; }}
    @keyframes lineGlow {{
      0%, 100% {{ opacity: 0.22; }}
      50% {{ opacity: 0.85; }}
    }}
    .bar {{ animation: lineGlow 3.6s ease-in-out {delay_s}s infinite; }}
    """
    body = f"""
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="6" fill="{t['surface']}" stroke="{t['border']}" />
  <text x="{width / 2}" y="21" text-anchor="middle" class="lbl">{esc(label.upper())}</text>
  <rect class="bar" x="18" y="{height - 3}" width="{width - 36}" height="1.5" rx="0.75" fill="{t['ink']}" />
    """
    return wrap_svg(width, height, css, body)


def render_cta_button(label: str, icon_key: str, theme: str = "dark", width: int = 148, delay_s: float = 0.0) -> str:
    """Render an executive button with an official SVG brand icon."""
    t = THEMES[theme]
    height = 38
    css = f"""
    .lbl {{ font-family: {FONT_SANS}; font-size: 13px; font-weight: 600; fill: {t['ink']}; }}
    .arr {{ font-family: {FONT_MONO}; font-size: 13px; fill: {t['muted']}; }}
    @keyframes subtlePulse {{
      0%, 100% {{ stroke-opacity: 0.7; }}
      50% {{ stroke-opacity: 1; }}
    }}
    .box {{ animation: subtlePulse 4s ease-in-out {delay_s}s infinite; }}
    """
    body = f"""
  <rect class="box" x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="8" fill="{t['surface']}" stroke="{t['border_strong']}" stroke-width="1" />
  {render_icon(icon_key, 14, 11, size=16, theme=theme)}
  <text x="38" y="23.5" class="lbl">{esc(label)}</text>
  <text x="{width - 16}" y="23.5" text-anchor="end" class="arr">↗</text>
    """
    return wrap_svg(width, height, css, body)
