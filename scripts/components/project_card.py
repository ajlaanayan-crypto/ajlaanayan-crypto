"""Animated clickable showcase card SVG component."""

import textwrap
from .svg_utils import FONT_MONO, FONT_SANS, LANG_COLORS, esc, img_to_data_uri, wrap_svg


def render_project_card(project: dict, bg_path: str, delay_s: float = 0.0) -> str:
    """Render a 580x190 animated dark-glass project showcase card."""
    bg_uri = img_to_data_uri(bg_path)
    title = project["title"]
    badge = project.get("badge", "PUBLIC")
    badge_color = project.get("badge_color", "#22D3EE")
    lang = project.get("language", "TypeScript")
    lang_color = LANG_COLORS.get(lang, "#38BDF8")
    stars = project.get("stars", 0)
    stack = project.get("stack", lang)

    wrapped = textwrap.wrap(project["description"], width=52)[:2]
    line1 = wrapped[0] if len(wrapped) > 0 else ""
    line2 = wrapped[1] if len(wrapped) > 1 else ""

    defs = f"""
    <clipPath id="cardClip">
      <rect x="0" y="0" width="580" height="190" rx="16" />
    </clipPath>
    <linearGradient id="topGlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{esc(badge_color)}" stop-opacity="0" />
      <stop offset="50%" stop-color="{esc(badge_color)}" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0" />
    </linearGradient>
    """

    css = f"""
    .title {{ font-family: {FONT_SANS}; font-size: 20px; font-weight: 700; fill: #F8FAFC; }}
    .badge {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {esc(badge_color)}; letter-spacing: 0.9px; }}
    .desc {{ font-family: {FONT_SANS}; font-size: 14px; fill: #94A3B8; }}
    .meta {{ font-family: {FONT_MONO}; font-size: 12.5px; fill: #CBD5E1; }}
    .arrow {{ font-family: {FONT_MONO}; font-size: 16px; font-weight: 700; fill: {esc(badge_color)}; }}

    @keyframes pulseBeacon {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.4; transform: scale(1.3); }}
    }}
    @keyframes arrowNudge {{
      0%, 100% {{ transform: translate(0px, 0px); opacity: 0.75; }}
      50% {{ transform: translate(4px, -2px); opacity: 1; }}
    }}
    @keyframes lineSweep {{
      0% {{ transform: translateX(-220px); }}
      100% {{ transform: translateX(620px); }}
    }}
    .beacon {{ transform-box: fill-box; transform-origin: center; animation: pulseBeacon 2.6s ease-in-out {delay_s}s infinite; }}
    .nudge {{ animation: arrowNudge 2.4s ease-in-out {delay_s}s infinite; }}
    .top-sweep {{ animation: lineSweep 6s linear {delay_s}s infinite; }}
    """

    badge_w = max(84, len(badge) * 8 + 30)

    body = f"""
  <g clip-path="url(#cardClip)">
    <image href="{bg_uri}" x="0" y="0" width="580" height="190" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="580" height="190" fill="#060A14" fill-opacity="0.78" />

    <!-- Animated top shimmer line -->
    <rect class="top-sweep" x="0" y="0" width="180" height="2" fill="url(#topGlow)" />

    <!-- Badge -->
    <rect x="24" y="22" width="{badge_w}" height="24" rx="12" fill="#0F172A" fill-opacity="0.9" stroke="{esc(badge_color)}" stroke-opacity="0.35" />
    <circle class="beacon" cx="38" cy="34" r="3.5" fill="{esc(badge_color)}" />
    <text x="48" y="38" class="badge">{esc(badge)}</text>

    <!-- Open link arrow -->
    <text class="arrow nudge" x="540" y="39">↗</text>

    <!-- Title & description -->
    <text x="24" y="80" class="title">{esc(title)}</text>
    <text x="24" y="108" class="desc">{esc(line1)}</text>
    <text x="24" y="128" class="desc">{esc(line2)}</text>

    <!-- Footer metadata -->
    <line x1="24" y1="148" x2="556" y2="148" stroke="#1E293B" stroke-width="1" />
    <circle cx="30" cy="168" r="5" fill="{esc(lang_color)}" />
    <text x="43" y="172" class="meta">{esc(lang)}<tspan fill="#475569" dx="8">•</tspan><tspan fill="#94A3B8" dx="8">{esc(stack)}</tspan></text>
    <text x="554" y="172" text-anchor="end" class="meta">★ {esc(stars)}</text>

    <rect x="0.75" y="0.75" width="578.5" height="188.5" rx="15.5" stroke="#1E293B" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(580, 190, css, body, defs)
