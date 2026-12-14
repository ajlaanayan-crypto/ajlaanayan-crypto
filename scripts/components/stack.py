"""Dual-theme infinite marquee of engineering stack tiles with official SVG logos."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, img_to_data_uri, wrap_svg

ROW_1 = [
    ("TypeScript", "typescript"),
    ("Python", "python"),
    ("Swift", "swift"),
    ("SwiftUI", "apple"),
    ("Kotlin", "kotlin"),
    ("Jetpack Compose", "jetpackcompose"),
    ("Next.js", "nextdotjs"),
    ("React", "react"),
    ("Three.js", "threedotjs"),
    ("C++", "cplusplus"),
]

ROW_2 = [
    ("Node.js", "nodedotjs"),
    ("Fastify", "fastify"),
    ("FastAPI", "fastapi"),
    ("Laravel", "laravel"),
    ("PostgreSQL", "postgresql"),
    ("Redis", "redis"),
    ("MongoDB", "mongodb"),
    ("Supabase", "supabase"),
    ("PyTorch", "pytorch"),
    ("Docker", "docker"),
]


def _render_tile_strip(items: list[tuple[str, str]], theme: str) -> tuple[str, int]:
    """Build one horizontal strip of architectural tiles with official brand icons."""
    t = THEMES[theme]
    x = 0
    parts = []
    for label, icon_key in items:
        w = max(112, len(label) * 8 + 56)
        parts.append(
            f'<g transform="translate({x}, 0)">'
            f'<rect x="0" y="0" width="{w}" height="42" rx="8" fill="{t["surface"]}" fill-opacity="0.92" stroke="{t["border"]}" />'
            + render_icon(icon_key, 14, 12, size=18, theme=theme)
            + f'<text x="41" y="25.5" class="tile">{esc(label)}</text>'
            f"</g>"
        )
        x += w + 14
    return "\n      ".join(parts), x


def render_stack_marquee(bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x174 dual-row animated infinite marquee with official logos."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    strip1, w1 = _render_tile_strip(ROW_1, theme)
    strip2, w2 = _render_tile_strip(ROW_2, theme)

    defs = f"""
    <clipPath id="stackClip">
      <rect x="0" y="0" width="1000" height="174" rx="12" />
    </clipPath>
    <linearGradient id="edgeFadeLeft" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg']}" stop-opacity="1" />
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="edgeFadeRight" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['bg']}" stop-opacity="0" />
      <stop offset="100%" stop-color="{t['bg']}" stop-opacity="1" />
    </linearGradient>
    """

    css = f"""
    .hdr {{ font-family: {FONT_MONO}; font-size: 11.5px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.5px; }}
    .tile {{ font-family: {FONT_SANS}; font-size: 13.5px; font-weight: 600; fill: {t['ink']}; }}

    @keyframes scrollLeft {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-{w1}px); }}
    }}
    @keyframes scrollRight {{
      0% {{ transform: translateX(-{w2}px); }}
      100% {{ transform: translateX(0px); }}
    }}
    .track1 {{ animation: scrollLeft 32s linear infinite; }}
    .track2 {{ animation: scrollRight 36s linear infinite; }}
    """

    body = f"""
  <g clip-path="url(#stackClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="174" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="174" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <text x="26" y="29" class="hdr">ENGINEERING STACK &amp; TOOLING</text>

    <!-- Row 1 -->
    <g transform="translate(0, 46)">
      <g class="track1">
        <g>{strip1}</g>
        <g transform="translate({w1}, 0)">{strip1}</g>
      </g>
    </g>

    <!-- Row 2 -->
    <g transform="translate(0, 104)">
      <g class="track2">
        <g>{strip2}</g>
        <g transform="translate({w2}, 0)">{strip2}</g>
      </g>
    </g>

    <!-- Smooth edge fades -->
    <rect x="0" y="38" width="68" height="136" fill="url(#edgeFadeLeft)" />
    <rect x="932" y="38" width="68" height="136" fill="url(#edgeFadeRight)" />
    <rect x="0.75" y="0.75" width="998.5" height="172.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 174, css, body, defs)
