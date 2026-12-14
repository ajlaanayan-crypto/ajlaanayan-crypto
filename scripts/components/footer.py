"""Minimal dual-theme sculptural wave footer without auto-sync clutter."""

from .icons import render_icon
from .svg_utils import FONT_MONO, THEMES, img_to_data_uri, wrap_svg


def render_footer(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render an 1000x84 minimal abstract wave footer."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)

    defs = f"""
    <clipPath id="footClip">
      <rect x="0" y="0" width="1000" height="84" rx="12" />
    </clipPath>
    <linearGradient id="waveStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0.06" />
      <stop offset="50%" stop-color="{t['ink']}" stop-opacity="0.5" />
      <stop offset="100%" stop-color="{t['ink']}" stop-opacity="0.06" />
    </linearGradient>
    """

    css = f"""
    .txt {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: {t['ink_2']}; letter-spacing: 1px; }}
    .sub {{ font-family: {FONT_MONO}; font-size: 11px; fill: {t['muted']}; letter-spacing: 0.8px; }}
    """

    body = f"""
  <g clip-path="url(#footClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="84" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="84" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <path d="M 0 22 Q 250 8 500 22 T 1000 22" stroke="url(#waveStroke)" stroke-width="1.2" fill="none">
      <animate attributeName="d"
        values="M 0 22 Q 250 8 500 22 T 1000 22; M 0 22 Q 250 36 500 22 T 1000 22; M 0 22 Q 250 8 500 22 T 1000 22"
        dur="8s" repeatCount="indefinite" />
    </path>

    {render_icon("github", 28, 45, size=16, theme=theme)}
    <text x="54" y="57" class="txt">MOHAMMAD AYAN  ·  SYSTEMS, APPLE/ANDROID &amp; APPLIED AI</text>
    <text x="972" y="57" text-anchor="end" class="sub">IIT MADRAS</text>

    <rect x="0.75" y="0.75" width="998.5" height="82.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 84, css, body, defs)
