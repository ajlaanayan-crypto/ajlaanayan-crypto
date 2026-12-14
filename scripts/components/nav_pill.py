"""Minimal animated navigation & CTA pill component."""

from .svg_utils import FONT_MONO, esc, wrap_svg


def render_nav_pill(label: str, dot_color: str = "#22D3EE", width: int = 138, delay_s: float = 0.0) -> str:
    """Render a minimal dark-glass animated pill button SVG."""
    height = 36
    css = f"""
    .lbl {{ font-family: {FONT_MONO}; font-size: 13px; font-weight: 600; fill: #E2E8F0; letter-spacing: 0.4px; }}
    @keyframes dotPulse {{
      0%, 100% {{ opacity: 0.95; transform: scale(1); }}
      50% {{ opacity: 0.4; transform: scale(1.3); }}
    }}
    @keyframes borderShimmer {{
      0%, 100% {{ stroke-opacity: 0.25; }}
      50% {{ stroke-opacity: 0.65; }}
    }}
    .dot {{ transform-box: fill-box; transform-origin: center; animation: dotPulse 2.6s ease-in-out {delay_s}s infinite; }}
    .frame {{ animation: borderShimmer 4s ease-in-out {delay_s}s infinite; }}
    """
    body = f"""
  <rect class="frame" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10" fill="#0B1120" stroke="{esc(dot_color)}" stroke-width="1" />
  <circle class="dot" cx="18" cy="{height // 2}" r="3.5" fill="{esc(dot_color)}" />
  <text x="32" y="22.5" class="lbl">{esc(label)}</text>
    """
    return wrap_svg(width, height, css, body)
