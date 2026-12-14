"""Dual-theme frameless animated engineering stack marquee with official logos."""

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


def _render_frameless_strip(items: list[tuple[str, str]], theme: str) -> tuple[str, int]:
    """Build a frameless horizontal strip of official logos + crisp typography."""
    x = 0
    parts = []
    for label, icon_key in items:
        w = max(92, len(label) * 8 + 40)
        parts.append(
            f'<g transform="translate({x}, 0)">'
            + render_icon(icon_key, 0, 5, size=20, theme=theme)
            + f'<text x="29" y="20" class="tile">{esc(label)}</text>'
            f"</g>"
        )
        x += w + 26
    return "\n      ".join(parts), x


def render_stack_marquee(bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x154 frameless dual-row animated marquee with official logos."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    strip1, w1 = _render_frameless_strip(ROW_1, theme)
    strip2, w2 = _render_frameless_strip(ROW_2, theme)

    defs = f"""
    <clipPath id="stackClip">
      <rect x="0" y="0" width="1000" height="154" rx="12" />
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
    .hdr {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.6px; }}
    .tile {{ font-family: {FONT_SANS}; font-size: 14.5px; font-weight: 600; fill: {t['ink']}; }}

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
    <image href="{bg_uri}" x="0" y="0" width="1000" height="154" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="154" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <text x="28" y="30" class="hdr">ENGINEERING STACK</text>

    <g transform="translate(0, 50)">
      <g class="track1">
        <g>{strip1}</g>
        <g transform="translate({w1}, 0)">{strip1}</g>
      </g>
    </g>

    <g transform="translate(0, 100)">
      <g class="track2">
        <g>{strip2}</g>
        <g transform="translate({w2}, 0)">{strip2}</g>
      </g>
    </g>

    <rect x="0" y="38" width="72" height="116" fill="url(#edgeFadeLeft)" />
    <rect x="928" y="38" width="72" height="116" fill="url(#edgeFadeRight)" />
    <rect x="0.75" y="0.75" width="998.5" height="152.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 154, css, body, defs)
