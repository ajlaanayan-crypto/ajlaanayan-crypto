"""Luxury architectural project showcase card (zero pills, frameless official logos)."""

import textwrap
from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, LANG_ICON_KEYS, THEMES, esc, img_to_data_uri, wrap_svg


def render_project_card(project: dict, bg_path: str, theme: str = "dark", delay_s: float = 0.0) -> str:
    """Render a 580x192 editorial showcase card with frameless official stack logos."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    title = project["title"]
    index_tag = project.get("index_tag", "01 / PROJECT")
    lang = project.get("language", "TypeScript")
    lang_icon = LANG_ICON_KEYS.get(lang, "typescript")
    stars = project.get("stars", 0)
    stack_label = project.get("stack", lang)
    tech_icons = project.get("icons", [lang_icon])[:4]

    wrapped = textwrap.wrap(project["description"], width=54)[:2]
    line1 = wrapped[0] if len(wrapped) > 0 else ""
    line2 = wrapped[1] if len(wrapped) > 1 else ""

    # Frameless official icons cleanly aligned top-right
    icon_strip = []
    start_x = 554 - len(tech_icons) * 26 - 24
    for idx, ikey in enumerate(tech_icons):
        bx = start_x + idx * 26
        icon_strip.append(render_icon(ikey, bx, 26, size=16, theme=theme))

    defs = f"""
    <clipPath id="cardClip">
      <rect x="0" y="0" width="580" height="192" rx="12" />
    </clipPath>
    <linearGradient id="topLine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['ink']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t['ink']}" stop-opacity="0.55" />
      <stop offset="100%" stop-color="{t['ink']}" stop-opacity="0" />
    </linearGradient>
    """

    css = f"""
    .kicker {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.4px; }}
    .title {{ font-family: {FONT_SANS}; font-size: 20px; font-weight: 700; fill: {t['ink']}; letter-spacing: -0.3px; }}
    .desc {{ font-family: {FONT_SANS}; font-size: 14px; fill: {t['ink_2']}; }}
    .meta {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: {t['muted']}; }}
    .star {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 700; fill: {t['ink_2']}; }}
    .arrow {{ font-family: {FONT_MONO}; font-size: 15px; font-weight: 700; fill: {t['ink']}; }}

    @keyframes arrowNudge {{
      0%, 100% {{ transform: translate(0px, 0px); opacity: 0.65; }}
      50% {{ transform: translate(3px, -2px); opacity: 1; }}
    }}
    @keyframes lineSweep {{
      0% {{ transform: translateX(-200px); }}
      100% {{ transform: translateX(620px); }}
    }}
    .nudge {{ animation: arrowNudge 2.8s ease-in-out {delay_s}s infinite; }}
    .sweep {{ animation: lineSweep 7s linear {delay_s}s infinite; }}
    """

    body = f"""
  <g clip-path="url(#cardClip)">
    <image href="{bg_uri}" x="0" y="0" width="580" height="192" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="580" height="192" fill="{t['surface']}" fill-opacity="{t['card_overlay']}" />

    <rect class="sweep" x="0" y="0" width="160" height="1.5" fill="url(#topLine)" />

    <text x="24" y="38" class="kicker">{esc(index_tag)}</text>
    {''.join(icon_strip)}
    <text class="arrow nudge" x="556" y="39" text-anchor="end">↗</text>

    <text x="24" y="82" class="title">{esc(title)}</text>
    <text x="24" y="110" class="desc">{esc(line1)}</text>
    <text x="24" y="131" class="desc">{esc(line2)}</text>

    {render_icon(lang_icon, 24, 158, size=15, theme=theme)}
    <text x="46" y="170" class="meta">{esc(lang)}<tspan fill="{t['border_strong']}" dx="8">·</tspan><tspan dx="8">{esc(stack_label)}</tspan></text>
    <text x="556" y="170" text-anchor="end" class="star">★ {esc(stars)}</text>

    <rect x="0.75" y="0.75" width="578.5" height="190.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(580, 192, css, body, defs)
