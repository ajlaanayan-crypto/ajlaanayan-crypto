"""Smooth dual-track CSS infinite marquee component for the Tech Stack."""

from .svg_utils import FONT_MONO, esc, img_to_data_uri, wrap_svg

ROW_1 = [
    ("TypeScript", "#3178C6"),
    ("Python", "#3776AB"),
    ("Swift", "#F05138"),
    ("SwiftUI", "#007AFF"),
    ("Kotlin", "#A97BFF"),
    ("Jetpack Compose", "#4285F4"),
    ("Next.js", "#E2E8F0"),
    ("React", "#61DAFB"),
    ("Three.js", "#C084FC"),
    ("C++", "#38BDF8"),
]

ROW_2 = [
    ("Node.js", "#339933"),
    ("Fastify", "#E2E8F0"),
    ("FastAPI", "#10B981"),
    ("PostgreSQL", "#60A5FA"),
    ("Redis", "#EF4444"),
    ("MongoDB", "#47A248"),
    ("Supabase", "#3ECF8E"),
    ("Firebase", "#FBBF24"),
    ("PyTorch", "#EE4C2C"),
    ("Docker", "#0DB7ED"),
]


def _render_pill_strip(items: list[tuple[str, str]], y: int) -> tuple[str, int]:
    """Build one horizontal strip of glass pills and return (svg_markup, total_width)."""
    x = 0
    parts = []
    for label, color in items:
        w = max(92, len(label) * 9 + 42)
        parts.append(
            f'<g transform="translate({x}, {y})">'
            f'<rect x="0" y="0" width="{w}" height="38" rx="10" fill="#0B1120" fill-opacity="0.84" stroke="{esc(color)}" stroke-opacity="0.34" />'
            f'<circle cx="16" cy="19" r="4" fill="{esc(color)}" />'
            f'<text x="28" y="23.5" class="pill">{esc(label)}</text>'
            f"</g>"
        )
        x += w + 14
    return "\n      ".join(parts), x


def render_stack_marquee(bg_path: str) -> str:
    """Render a 1000x164 animated dual-row infinite marquee of technologies."""
    bg_uri = img_to_data_uri(bg_path)
    strip1, w1 = _render_pill_strip(ROW_1, 0)
    strip2, w2 = _render_pill_strip(ROW_2, 0)

    defs = """
    <clipPath id="stackClip">
      <rect x="0" y="0" width="1000" height="164" rx="16" />
    </clipPath>
    <linearGradient id="edgeFadeLeft" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#060913" stop-opacity="1" />
      <stop offset="100%" stop-color="#060913" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="edgeFadeRight" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#060913" stop-opacity="0" />
      <stop offset="100%" stop-color="#060913" stop-opacity="1" />
    </linearGradient>
    """

    css = f"""
    .hdr {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: #64748B; letter-spacing: 1.4px; }}
    .pill {{ font-family: {FONT_MONO}; font-size: 13.5px; font-weight: 600; fill: #E2E8F0; }}

    @keyframes scrollLeft {{
      0% {{ transform: translateX(0px); }}
      100% {{ transform: translateX(-{w1}px); }}
    }}
    @keyframes scrollRight {{
      0% {{ transform: translateX(-{w2}px); }}
      100% {{ transform: translateX(0px); }}
    }}
    .track1 {{ animation: scrollLeft 30s linear infinite; }}
    .track2 {{ animation: scrollRight 34s linear infinite; }}
    """

    body = f"""
  <g clip-path="url(#stackClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="164" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="164" fill="#060A14" fill-opacity="0.72" />

    <text x="24" y="28" class="hdr">CORE ENGINEERING STACK</text>

    <!-- Row 1 moving left -->
    <g transform="translate(0, 44)">
      <g class="track1">
        <g>{strip1}</g>
        <g transform="translate({w1}, 0)">{strip1}</g>
      </g>
    </g>

    <!-- Row 2 moving right -->
    <g transform="translate(0, 98)">
      <g class="track2">
        <g>{strip2}</g>
        <g transform="translate({w2}, 0)">{strip2}</g>
      </g>
    </g>

    <!-- Edge fade masks -->
    <rect x="0" y="36" width="76" height="128" fill="url(#edgeFadeLeft)" />
    <rect x="924" y="36" width="76" height="128" fill="url(#edgeFadeRight)" />
    <rect x="0.75" y="0.75" width="998.5" height="162.5" rx="15.5" stroke="#1E293B" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 164, css, body, defs)
