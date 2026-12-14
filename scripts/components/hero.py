"""Frameless luxury architectural hero banner (light & dark themes) with official logos."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, img_to_data_uri, wrap_svg

HERO_STACK_ICONS = ["typescript", "python", "swift", "kotlin", "nextdotjs", "pytorch", "postgresql", "docker"]


def render_hero_banner(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1200x360 pill-free luxury editorial hero banner."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    total_repos = stats.get("total_repos", 58)
    contributions = stats.get("yearly_contributions", 630)
    streak = stats.get("longest_streak", 6)

    # Frameless official icons cleanly spaced
    icon_strip = []
    for idx, key in enumerate(HERO_STACK_ICONS):
        ix = 54 + idx * 36
        icon_strip.append(render_icon(key, ix, 218, size=18, theme=theme))

    defs = f"""
    <clipPath id="heroClip">
      <rect x="0" y="0" width="1200" height="360" rx="14" />
    </clipPath>
    <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['scrim_start']}" stop-opacity="{t['scrim_op1']}" />
      <stop offset="52%" stop-color="{t['scrim_mid']}" stop-opacity="{t['scrim_op2']}" />
      <stop offset="86%" stop-color="{t['scrim_end']}" stop-opacity="{t['scrim_op3']}" />
      <stop offset="100%" stop-color="{t['scrim_end']}" stop-opacity="0.02" />
    </linearGradient>
    <linearGradient id="ruleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0.85" />
      <stop offset="65%" stop-color="{t['muted']}" stop-opacity="0.45" />
      <stop offset="100%" stop-color="{t['muted']}" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="shimmerSweep" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['shimmer']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t['shimmer']}" stop-opacity="0.05" />
      <stop offset="100%" stop-color="{t['shimmer']}" stop-opacity="0" />
    </linearGradient>
    """

    css = f"""
    .eyebrow {{ font-family: {FONT_MONO}; font-size: 11.5px; font-weight: 600; fill: {t['muted']}; letter-spacing: 2.2px; }}
    .title {{ font-family: {FONT_SANS}; font-size: 56px; font-weight: 800; fill: {t['ink']}; letter-spacing: -1.6px; }}
    .role {{ font-family: {FONT_SANS}; font-size: 18px; font-weight: 500; fill: {t['ink_2']}; letter-spacing: -0.2px; }}
    .metric-val {{ font-family: {FONT_SANS}; font-size: 24px; font-weight: 700; fill: {t['ink']}; }}
    .metric-lbl {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 600; fill: {t['muted']}; letter-spacing: 1.2px; }}

    @keyframes sweep {{
      0% {{ transform: translateX(-340px); }}
      100% {{ transform: translateX(1340px); }}
    }}
    @keyframes ruleBreath {{
      0%, 100% {{ width: 88px; opacity: 0.7; }}
      50% {{ width: 152px; opacity: 1; }}
    }}
    @keyframes role1 {{ 0%, 21% {{ opacity: 1; transform: translateY(0px); }} 25%, 96% {{ opacity: 0; transform: translateY(6px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
    @keyframes role2 {{ 0%, 22% {{ opacity: 0; transform: translateY(6px); }} 26%, 46% {{ opacity: 1; transform: translateY(0px); }} 50%, 100% {{ opacity: 0; transform: translateY(-5px); }} }}
    @keyframes role3 {{ 0%, 47% {{ opacity: 0; transform: translateY(6px); }} 51%, 71% {{ opacity: 1; transform: translateY(0px); }} 75%, 100% {{ opacity: 0; transform: translateY(-5px); }} }}
    @keyframes role4 {{ 0%, 72% {{ opacity: 0; transform: translateY(6px); }} 76%, 96% {{ opacity: 1; transform: translateY(0px); }} 100% {{ opacity: 0; transform: translateY(-5px); }} }}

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

    <text x="54" y="58" class="eyebrow">IIT MADRAS  ·  BS DATA SCIENCE  ·  SYSTEMS ARCHITECT</text>

    <text x="52" y="128" class="title">Mohammad Ayan</text>
    <rect class="rule" x="54" y="146" width="116" height="2" rx="1" fill="url(#ruleGrad)" />

    <text x="54" y="186" class="role r1">Distributed Systems, Cloud Architecture &amp; Microservices</text>
    <text x="54" y="186" class="role r2">Native macOS / iOS (Swift) &amp; Android (Kotlin Compose / KMP)</text>
    <text x="54" y="186" class="role r3">Applied Machine Learning, Edge Vision &amp; GenAI Engineering</text>
    <text x="54" y="186" class="role r4">Production Products, Developer Tooling &amp; Open Source</text>

    {''.join(icon_strip)}

    <g transform="translate(54, 294)">
      <text x="0" y="0" class="metric-val">{esc(total_repos)}</text>
      <text x="0" y="18" class="metric-lbl">REPOSITORIES</text>

      <text x="164" y="0" class="metric-val">{esc(contributions)}</text>
      <text x="164" y="18" class="metric-lbl">CONTRIBUTIONS</text>

      <text x="348" y="0" class="metric-val">{esc(streak)}d</text>
      <text x="348" y="18" class="metric-lbl">PEAK STREAK</text>
    </g>

    <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="13.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1200, 360, css, body, defs)
