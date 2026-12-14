"""Dual-theme live GitHub telemetry dashboard with official language logos."""

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, LANG_COLORS, LANG_ICON_KEYS, THEMES, esc, img_to_data_uri, wrap_svg


def render_telemetry_dashboard(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x316 live telemetry dashboard with official language marks."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    total_repos = stats.get("total_repos", 58)
    pub = stats.get("public_repos", 30)
    priv = stats.get("private_repos", 28)
    yearly = stats.get("yearly_contributions", 628)
    streak = stats.get("longest_streak", 6)
    prs = stats.get("total_prs", 4)
    langs = stats.get("languages", [])[:6]
    weekly = stats.get("weekly_totals", [2, 35, 0, 0, 108, 2, 0, 2, 7, 25, 1, 0, 14, 22, 26, 34])[-16:]

    max_lang_count = max((item["count"] for item in langs), default=1)
    total_lang_count = sum(item["count"] for item in langs) or 1

    lang_bars = []
    for i, item in enumerate(langs):
        name = item["name"]
        cnt = item["count"]
        pct = round(cnt * 100 / total_lang_count)
        bar_w = max(24, round((cnt / max_lang_count) * 190))
        color = LANG_COLORS.get(name, t["accent_soft"])
        icon_key = LANG_ICON_KEYS.get(name, "typescript")
        y = 78 + i * 36
        delay = round(0.15 + i * 0.12, 2)
        lang_bars.append(
            f'<g transform="translate(334, {y})">'
            + render_icon(icon_key, 0, 1, size=14, theme=theme)
            + f'<text x="22" y="13" class="lang-name">{esc(name)}</text>'
            f'<text x="278" y="13" text-anchor="end" class="lang-pct">{pct}%</text>'
            f'<rect x="0" y="21" width="278" height="6" rx="3" fill="{t["track"]}" />'
            f'<rect x="0" y="21" width="{bar_w}" height="6" rx="3" fill="{esc(color)}">'
            f'<animate attributeName="width" from="0" to="{bar_w}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f"</rect>"
            f"</g>"
        )

    max_wk = max(weekly) if weekly and max(weekly) > 0 else 1
    spark_bars = []
    for i, val in enumerate(weekly):
        bh = max(6, round((val / max_wk) * 130))
        bx = 668 + i * 19
        by = 240 - bh
        delay = round(0.15 + i * 0.05, 2)
        fill = t["spark_hot"] if i >= len(weekly) - 3 else t["spark_dim"]
        opacity = "0.95" if i >= len(weekly) - 3 else "0.55"
        spark_bars.append(
            f'<rect x="{bx}" y="{by}" width="12" height="{bh}" rx="3" fill="{fill}" fill-opacity="{opacity}">'
            f'<animate attributeName="height" from="4" to="{bh}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f'<animate attributeName="y" from="236" to="{by}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f"</rect>"
        )

    defs = """
    <clipPath id="telClip">
      <rect x="0" y="0" width="1000" height="316" rx="12" />
    </clipPath>
    """

    css = f"""
    .sec-hdr {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.4px; }}
    .kpi-num {{ font-family: {FONT_SANS}; font-size: 29px; font-weight: 800; fill: {t['ink']}; }}
    .kpi-sub {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 500; fill: {t['muted']}; letter-spacing: 0.5px; }}
    .lang-name {{ font-family: {FONT_SANS}; font-size: 13px; font-weight: 600; fill: {t['ink']}; }}
    .lang-pct {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: {t['muted']}; }}
    .live-txt {{ font-family: {FONT_MONO}; font-size: 10.5px; fill: {t['emerald']}; font-weight: 700; letter-spacing: 1px; }}
    @keyframes pulseLive {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .live-dot {{ animation: pulseLive 2.2s ease-in-out infinite; }}
    """

    body = f"""
  <g clip-path="url(#telClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="316" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="316" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <!-- Header -->
    <text x="28" y="34" class="sec-hdr">GITHUB TELEMETRY</text>
    <circle class="live-dot" cx="890" cy="30" r="3.5" fill="{t['emerald']}" />
    <text x="901" y="34" class="live-txt">AUTO-SYNCED</text>
    <line x1="28" y1="48" x2="972" y2="48" stroke="{t['border']}" stroke-width="1" />

    <!-- Column 1: Architectural KPI Blocks -->
    <g transform="translate(28, 66)">
      <rect x="0" y="0" width="272" height="70" rx="8" fill="{t['surface']}" fill-opacity="0.92" stroke="{t['border']}" />
      <text x="18" y="35" class="kpi-num">{esc(yearly)}</text>
      <text x="18" y="55" class="kpi-sub">12M CONTRIBUTIONS · {esc(prs)} PRs</text>

      <rect x="0" y="82" width="272" height="70" rx="8" fill="{t['surface']}" fill-opacity="0.92" stroke="{t['border']}" />
      <text x="18" y="117" class="kpi-num">{esc(total_repos)}</text>
      <text x="18" y="137" class="kpi-sub">{esc(pub)} PUBLIC · {esc(priv)} PRIVATE REPOS</text>

      <rect x="0" y="164" width="272" height="70" rx="8" fill="{t['surface']}" fill-opacity="0.92" stroke="{t['border']}" />
      <text x="18" y="199" class="kpi-num">{esc(streak)}d</text>
      <text x="18" y="219" class="kpi-sub">PEAK CONTRIBUTION STREAK</text>
    </g>

    <!-- Column 2: Language Footprint w/ Official Logos -->
    <text x="334" y="68" class="sec-hdr">LANGUAGE FOOTPRINT</text>
    {''.join(lang_bars)}

    <!-- Column 3: 16-Week Velocity -->
    <text x="668" y="68" class="sec-hdr">16-WEEK MOMENTUM</text>
    <rect x="652" y="82" width="320" height="178" rx="8" fill="{t['surface']}" fill-opacity="0.88" stroke="{t['border']}" />
    {''.join(spark_bars)}
    <text x="668" y="280" class="kpi-sub">16 weeks ago</text>
    <text x="970" y="280" text-anchor="end" class="kpi-sub">This week</text>

    <rect x="0.75" y="0.75" width="998.5" height="314.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 316, css, body, defs)
