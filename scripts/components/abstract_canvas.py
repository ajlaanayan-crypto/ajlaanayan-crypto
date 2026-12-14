"""Generative luxury abstract architectural constellation centerpiece."""

import math
from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, img_to_data_uri, wrap_svg


def render_abstract_constellation(bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x216 sculptural abstract canvas with orbiting official tech marks."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)

    cx, cy = 770, 108
    outer_icons = ["typescript", "python", "swift", "kotlin", "nextdotjs", "pytorch", "postgresql", "docker"]
    orbit_nodes = []
    for i, key in enumerate(outer_icons):
        angle = (2 * math.pi * i) / len(outer_icons)
        r = 76 if i % 2 == 0 else 48
        nx = cx + r * math.cos(angle)
        ny = cy + r * math.sin(angle)
        orbit_nodes.append(render_icon(key, round(nx - 8, 2), round(ny - 8, 2), size=16, theme=theme))

    defs = f"""
    <clipPath id="absClip">
      <rect x="0" y="0" width="1000" height="216" rx="12" />
    </clipPath>
    <linearGradient id="absWave1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0.04" />
      <stop offset="50%" stop-color="{t['ink']}" stop-opacity="0.32" />
      <stop offset="100%" stop-color="{t['ink']}" stop-opacity="0.04" />
    </linearGradient>
    <linearGradient id="absWave2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['accent_soft']}" stop-opacity="0.04" />
      <stop offset="50%" stop-color="{t['accent_soft']}" stop-opacity="0.35" />
      <stop offset="100%" stop-color="{t['accent_soft']}" stop-opacity="0.04" />
    </linearGradient>
    """

    css = f"""
    .kicker {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.8px; }}
    .quote {{ font-family: {FONT_SANS}; font-size: 22px; font-weight: 700; fill: {t['ink']}; letter-spacing: -0.4px; }}
    .sub {{ font-family: {FONT_SANS}; font-size: 14px; fill: {t['ink_2']}; }}
    .core {{ font-family: {FONT_MONO}; font-size: 9.5px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.4px; }}
    """

    body = f"""
  <g clip-path="url(#absClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="216" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="216" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <!-- Animated sculptural parametric curves -->
    <path d="M 0 164 Q 240 120 480 160 T 1000 148" stroke="url(#absWave1)" stroke-width="1.3" fill="none">
      <animate attributeName="d"
        values="M 0 164 Q 240 120 480 160 T 1000 148; M 0 150 Q 240 185 480 144 T 1000 168; M 0 164 Q 240 120 480 160 T 1000 148"
        dur="10s" repeatCount="indefinite" />
    </path>
    <path d="M 0 182 Q 260 150 520 176 T 1000 170" stroke="url(#absWave2)" stroke-width="1.1" fill="none">
      <animate attributeName="d"
        values="M 0 182 Q 260 150 520 176 T 1000 170; M 0 170 Q 260 198 520 162 T 1000 186; M 0 182 Q 260 150 520 176 T 1000 170"
        dur="13s" repeatCount="indefinite" />
    </path>

    <!-- Editorial Manifesto -->
    <text x="34" y="48" class="kicker">ARCHITECTURAL PRINCIPLES</text>
    <text x="34" y="88" class="quote">Minimal interfaces, resilient systems,</text>
    <text x="34" y="116" class="quote">and native precision.</text>
    <text x="34" y="152" class="sub">Bridging distributed cloud orchestration, Swift &amp; Kotlin mobile apps, and applied AI.</text>

    <!-- Concentric Orbital Astrolabe + Frameless Official Logos -->
    <g>
      <circle cx="{cx}" cy="{cy}" r="88" stroke="{t['border_strong']}" stroke-width="0.9" stroke-dasharray="3 6">
        <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="40s" repeatCount="indefinite" />
      </circle>
      <circle cx="{cx}" cy="{cy}" r="60" stroke="{t['border_strong']}" stroke-width="1" stroke-dasharray="14 8">
        <animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="28s" repeatCount="indefinite" />
      </circle>
      <circle cx="{cx}" cy="{cy}" r="22" stroke="{t['border_strong']}" stroke-width="1" fill="{t['surface']}" fill-opacity="0.7" />
      <text x="{cx}" y="{cy + 3}" text-anchor="middle" class="core">CORE</text>
      <g>
        <animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="48s" repeatCount="indefinite" />
        {''.join(orbit_nodes)}
      </g>
    </g>

    <rect x="0.75" y="0.75" width="998.5" height="214.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 216, css, body, defs)
