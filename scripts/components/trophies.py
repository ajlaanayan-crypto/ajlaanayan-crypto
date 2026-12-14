"""Luxury architectural Trophies & Milestones component (light & dark themes)."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, img_to_data_uri, wrap_svg


def _trophy_crest(cx: float, cy: float, tier_color: str, icon_key: str, theme: str, delay_s: float) -> str:
    """Render an understated metallic trophy crest with official icon inside."""
    t = THEMES[theme]
    return f"""
    <g transform="translate({cx}, {cy})">
      <circle cx="0" cy="0" r="24" fill="{t['surface']}" fill-opacity="0.9" stroke="{tier_color}" stroke-width="1.3" stroke-opacity="0.85" />
      <circle cx="0" cy="0" r="28" stroke="{tier_color}" stroke-width="0.7" stroke-opacity="0.35" stroke-dasharray="3 4">
        <animateTransform attributeName="transform" type="rotate" from="0 0 0" to="360 0 0" dur="28s" begin="{delay_s}s" repeatCount="indefinite" />
      </circle>
      {render_icon(icon_key, -8.5, -8.5, size=17, theme=theme)}
    </g>
    """


def render_trophies(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x218 luxury trophy & milestone gallery backed by abstract artwork."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)

    total_repos = stats.get("total_repos", 58)
    yearly = stats.get("yearly_contributions", 630)
    lang_count = len(stats.get("languages", [])) or 8

    gold = "#B45309" if theme == "light" else "#FBBF24"
    platinum = "#334155" if theme == "light" else "#E2E8F0"
    sapphire = "#1D4ED8" if theme == "light" else "#60A5FA"
    emerald = t["emerald"]

    medals = [
        ("ARCHITECT", "S", f"{total_repos} Repos", gold, "github"),
        ("VELOCITY", "S", f"{yearly} Activity", platinum, "vercel"),
        ("POLYGLOT", "A+", f"{lang_count}+ Stacks", sapphire, "typescript"),
        ("APPLE & KMP", "S", "Swift · Kotlin", gold, "apple"),
        ("HACKATHON", "A+", "SIH '26 · Forge", emerald, "python"),
        ("APPLIED AI", "A+", "Vision · GenAI", sapphire, "pytorch"),
    ]

    cols = []
    for idx, (title, rank, sub, tier_color, icon_key) in enumerate(medals):
        col_x = 34 + idx * 158
        delay = round(idx * 0.3, 2)
        cols.append(
            f'<g transform="translate({col_x}, 62)">'
            + _trophy_crest(72, 34, tier_color, icon_key, theme, delay)
            + f'<text x="72" y="84" text-anchor="middle" class="rank" fill="{tier_color}">RANK {esc(rank)}</text>'
            + f'<text x="72" y="104" text-anchor="middle" class="m-title">{esc(title)}</text>'
            + f'<text x="72" y="122" text-anchor="middle" class="m-sub">{esc(sub)}</text>'
            + "</g>"
        )

    defs = f"""
    <clipPath id="trClip">
      <rect x="0" y="0" width="1000" height="218" rx="12" />
    </clipPath>
    <linearGradient id="trSheen" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['shimmer']}" stop-opacity="0" />
      <stop offset="50%" stop-color="{t['shimmer']}" stop-opacity="0.05" />
      <stop offset="100%" stop-color="{t['shimmer']}" stop-opacity="0" />
    </linearGradient>
    """

    css = f"""
    .hdr {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.6px; }}
    .rank {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 700; letter-spacing: 1.4px; }}
    .m-title {{ font-family: {FONT_SANS}; font-size: 13px; font-weight: 700; fill: {t['ink']}; letter-spacing: 0.4px; }}
    .m-sub {{ font-family: {FONT_MONO}; font-size: 11px; fill: {t['muted']}; }}
    @keyframes sheen {{
      0% {{ transform: translateX(-280px); }}
      100% {{ transform: translateX(1280px); }}
    }}
    .sheen {{ animation: sheen 9s linear infinite; }}
    """

    body = f"""
  <g clip-path="url(#trClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="218" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="218" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />
    <rect class="sheen" x="0" y="0" width="240" height="218" fill="url(#trSheen)" />

    <text x="30" y="38" class="hdr">HONORS &amp; MILESTONES</text>
    {''.join(cols)}

    <rect x="0.75" y="0.75" width="998.5" height="216.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 218, css, body, defs)
