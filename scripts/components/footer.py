"""Minimal animated footer banner with embedded generated panel background."""

from .svg_utils import FONT_MONO, esc, img_to_data_uri, wrap_svg


def render_footer(stats: dict, bg_path: str) -> str:
    """Render a 1000x92 minimal animated footer wave with build timestamp."""
    bg_uri = img_to_data_uri(bg_path)
    updated = stats.get("updated_date", "2026-12-15")

    defs = """
    <clipPath id="footClip">
      <rect x="0" y="0" width="1000" height="92" rx="14" />
    </clipPath>
    <linearGradient id="waveStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.15" />
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0.15" />
    </linearGradient>
    """

    css = f"""
    .txt {{ font-family: {FONT_MONO}; font-size: 12.5px; font-weight: 600; fill: #CBD5E1; letter-spacing: 0.7px; }}
    .sub {{ font-family: {FONT_MONO}; font-size: 11px; fill: #64748B; }}
    @keyframes dotBlink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .dot {{ animation: dotBlink 2.2s ease-in-out infinite; }}
    """

    body = f"""
  <g clip-path="url(#footClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="92" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="92" fill="#060A14" fill-opacity="0.82" />

    <!-- Animated subtle energy line -->
    <path d="M 0 24 Q 250 8 500 24 T 1000 24" stroke="url(#waveStroke)" stroke-width="1.5" fill="none">
      <animate attributeName="d"
        values="M 0 24 Q 250 8 500 24 T 1000 24; M 0 24 Q 250 40 500 24 T 1000 24; M 0 24 Q 250 8 500 24 T 1000 24"
        dur="7s" repeatCount="indefinite" />
    </path>

    <circle class="dot" cx="30" cy="58" r="4" fill="#10B981" />
    <text x="44" y="62" class="txt">MOHAMMAD AYAN • SYSTEMS, NATIVE APPLE/ANDROID &amp; APPLIED AI</text>
    <text x="970" y="62" text-anchor="end" class="sub">SYNCED {esc(updated)}</text>

    <rect x="0.75" y="0.75" width="998.5" height="90.5" rx="13.5" stroke="#1E293B" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 92, css, body, defs)
