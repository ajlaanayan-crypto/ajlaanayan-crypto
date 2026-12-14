"""Luxury architectural hero banner component (light & dark themes) with official icons."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, img_to_data_uri, wrap_svg

HERO_STACK_ICONS = ["typescript", "python", "swift", "kotlin", "nextdotjs", "pytorch", "postgresql", "docker"]


def render_hero_banner(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1200x360 luxury editorial hero banner with generated abstract artwork."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    total_repos = stats.get("total_repos", 58)
    contributions = stats.get("yearly_contributions", 628)
    streak = stats.get("longest_streak", 6)

    icon_strip = []
    for idx, key in enumerate(HERO_STACK_ICONS):
        ix = 52 + idx * 34
        icon_strip.append(
            f'<rect x="{ix}" y="218" width="26" height="26" rx="6" fill="{t["surface"]}" fill-opacity="{t["surface_alpha"]}" stroke="{t["border"]}" />'
            + render_icon(key, ix + 5, 223, size=16, theme=theme)
        )

    defs = f"""
    <clipPath id="heroClip">
      <rect x="0" y="0" width="1200" height="360" rx="14" />
    </clipPath>
    <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['scrim_start']}" stop-opacity="{t['scrim_op1']}" />
      <stop offset="52%" stop-color="{t['scrim_mid']}" stop-opacity="{t['scrim_op2']}" />
      <stop offset="85%" stop-color="{t['scrim_end']}" stop-opacity="{t['scrim_op3']}" />
      <stop offset="100%" stop-color="{t['scrim_end']}" stop-opacity="0.02" />
    </linearGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0.9" />
      <stop offset="65%" stop-color="{t['muted']}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{t['muted']}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="shimmerSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['shimmer']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t['shimmer']}" stop-opacity="0.05" />
      <stop offset="100%" stop-color="{t['shimmer']}" stop-opacity="0" />
    </linearGradient>
    """

    css = f"""
    .eyebrow {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: {t['muted']}; letter-spacing: 2px; }}
    .title {{ font-family: {FONT_SANS}; font-size: 54px; font-weight: 800; fill: {t['ink']}; letter-spacing: -1.5px; }}
    .role {{ font-family: {FONT_SANS}; font-size: 18px; font-weight: 500; fill: {t['ink_2']}; letter-spacing: -0.2px; }}
    .metric-val {{ font-family: {FONT_SANS}; font-size: 22px; font-weight: 700; fill: {t['ink']}; }}
    .metric-lbl {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 500; fill: {t['muted']}; letter-spacing: 0.9px; }}

    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.4; transform: scale(1.25); }}
    }}
    @keyframes sweep {{
      0% {{ transform: translateX(-340px); }}
      100% {{ transform: translateX(1340px); }}
    }}
    @keyframes ruleBreath {{
      0%, 100% {{ width: 96px; opacity: 0.75; }}
      50% {{ width: 156px; opacity: 1; }}
    }}
    @keyframes role1 {{ 0%, 21% {{ opacity: 1; transform: translateY(0px); }} 25%, 96% {{ opacity: 0; transform: translateY(6px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
    @keyframes role2 {{ 0%, 22% {{ opacity: 0; transform: translateY(6px); }} 26%, 46% {{ opacity: 1; transform: translateY(0px); }} 50%, 100% {{ opacity: 0; transform: translateY(-5px); }} }}
    @keyframes role3 {{ 0%, 47% {{ opacity: 0; transform: translateY(6px); }} 51%, 71% {{ opacity: 1; transform: translateY(0px); }} 75%, 100% {{ opacity: 0; transform: translateY(-5px); }} }}
    @keyframes role4 {{ 0%, 72% {{ opacity: 0; transform: translateY(6px); }} 76%, 96% {{ opacity: 1; transform: translateY(0px); }} 100% {{ opacity: 0; transform: translateY(-5px); }} }}

    .dot-live {{ transform-box: fill-box; transform-origin: center; animation: pulseDot 2.4s ease-in-out infinite; }}
    .scan {{ animation: sweep 8.5s linear infinite; }}
    .rule {{ animation: ruleBreath 5s ease-in-out infinite; }}
    .r1 {{ animation: role1 14s ease-in-out infinite; }}
    .r2 {{ animation: role2 14s ease-in-out infinite; }}
    .r3 {{ animation: role3 14s ease-in-out infinite; }}
    .r4 {{ animation: role4 14s ease-in-out infinite; }}
    """

    body = f"""
  <g clip-path="url(#heroClip)">
    <image href="{bg_uri}" x="0" y="0" width="1200" height="360" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1200" height="360" fill="url(#leftScrim)" />
    <rect class="scan" x="0" y="0" width="280" height="360" fill="url(#shimmerSweep)" />

    <!-- Editorial Eyebrow -->
    <circle class="dot-live" cx="56" cy="54" r="3.5" fill="{t['emerald']}" />
    <text x="70" y="58" class="eyebrow">IIT MADRAS  ·  BS DATA SCIENCE  ·  SYSTEMS ARCHITECT</text>

    <!-- Primary Wordmark -->
    <text x="52" y="130" class="title">Mohammad Ayan</text>
    <rect class="rule" x="52" y="148" width="120" height="2" rx="1" fill="url(#ruleGrad)" />

    <!-- Animated Role Lines -->
    <text x="52" y="188" class="role r1">Distributed Systems, Cloud Architecture &amp; Microservices</text>
    <text x="52" y="188" class="role r2">Native macOS / iOS (Swift) &amp; Android (Kotlin Compose / KMP)</text>
    <text x="52" y="188" class="role r3">Applied Machine Learning, Edge Vision &amp; GenAI Engineering</text>
    <text x="52" y="188" class="role r4">Production Products, Developer Tooling &amp; Open Source</text>

    <!-- Official Stack Icons Strip -->
    {''.join(icon_strip)}

    <!-- Architectural KPI Strip (No Pills) -->
    <g transform="translate(52, 270)">
      <line x1="0" y1="0" x2="540" y2="0" stroke="{t['border']}" stroke-width="1" />

      <text x="0" y="28" class="metric-val">{esc(total_repos)}</text>
      <text x="0" y="46" class="metric-lbl">REPOSITORIES</text>

      <line x1="146" y1="12" x2="146" y2="48" stroke="{t['border']}" stroke-width="1" />
      <text x="172" y="28" class="metric-val">{esc(contributions)}</text>
      <text x="172" y="46" class="metric-lbl">12M CONTRIBUTIONS</text>

      <line x1="358" y1="12" x2="358" y2="48" stroke="{t['border']}" stroke-width="1" />
      <text x="384" y="28" class="metric-val">{esc(streak)}d</text>
      <text x="384" y="46" class="metric-lbl">PEAK STREAK</text>
    </g>

    <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="13.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1200, 360, css, body, defs)
