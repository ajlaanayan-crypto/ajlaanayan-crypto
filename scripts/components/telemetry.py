"""Animated & dynamic GitHub telemetry dashboard SVG component."""

from .svg_utils import FONT_MONO, FONT_SANS, LANG_COLORS, esc, img_to_data_uri, wrap_svg


def render_telemetry_dashboard(stats: dict, bg_path: str) -> str:
    """Render a 1000x310 live analytics panel with animated language bars and weekly momentum."""
    bg_uri = img_to_data_uri(bg_path)
    total_repos = stats.get("total_repos", 58)
    pub = stats.get("public_repos", 30)
    priv = stats.get("private_repos", 28)
    yearly = stats.get("yearly_contributions", 628)
    streak = stats.get("longest_streak", 14)
    prs = stats.get("total_prs", 4)
    langs = stats.get("languages", [])[:6]
    weekly = stats.get("weekly_totals", [4, 12, 8, 18, 25, 14, 9, 22, 31, 19, 28, 42, 35, 50, 38, 64])[-16:]

    max_lang_count = max((item["count"] for item in langs), default=1)
    total_lang_count = sum(item["count"] for item in langs) or 1

    lang_bars = []
    for i, item in enumerate(langs):
        name = item["name"]
        cnt = item["count"]
        pct = round(cnt * 100 / total_lang_count)
        bar_w = max(24, round((cnt / max_lang_count) * 190))
        color = LANG_COLORS.get(name, "#22D3EE")
        y = 74 + i * 36
        delay = round(0.15 + i * 0.12, 2)
        lang_bars.append(
            f'<g transform="translate(334, {y})">'
            f'<text x="0" y="13" class="lang-name">{esc(name)}</text>'
            f'<text x="278" y="13" text-anchor="end" class="lang-pct">{pct}%</text>'
            f'<rect x="0" y="20" width="278" height="7" rx="3.5" fill="#1E293B" fill-opacity="0.7" />'
            f'<rect x="0" y="20" width="{bar_w}" height="7" rx="3.5" fill="{esc(color)}">'
            f'<animate attributeName="width" from="0" to="{bar_w}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f"</rect>"
            f"</g>"
        )

    max_wk = max(weekly) if weekly and max(weekly) > 0 else 1
    spark_bars = []
    for i, val in enumerate(weekly):
        bh = max(6, round((val / max_wk) * 130))
        bx = 668 + i * 19
        by = 236 - bh
        delay = round(0.15 + i * 0.05, 2)
        fill = "#22D3EE" if i >= len(weekly) - 3 else "#6366F1"
        opacity = "0.95" if i >= len(weekly) - 3 else "0.72"
        spark_bars.append(
            f'<rect x="{bx}" y="{by}" width="12" height="{bh}" rx="4" fill="{fill}" fill-opacity="{opacity}">'
            f'<animate attributeName="height" from="4" to="{bh}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f'<animate attributeName="y" from="232" to="{by}" dur="0.9s" begin="{delay}s" fill="freeze" />'
            f"</rect>"
        )

    defs = """
    <clipPath id="telClip">
      <rect x="0" y="0" width="1000" height="310" rx="16" />
    </clipPath>
    """

    css = f"""
    .sec-hdr {{ font-family: {FONT_MONO}; font-size: 11.5px; font-weight: 700; fill: #64748B; letter-spacing: 1.3px; }}
    .kpi-num {{ font-family: {FONT_SANS}; font-size: 30px; font-weight: 800; fill: #F8FAFC; }}
    .kpi-sub {{ font-family: {FONT_MONO}; font-size: 11.5px; fill: #94A3B8; }}
    .lang-name {{ font-family: {FONT_MONO}; font-size: 12.5px; font-weight: 600; fill: #E2E8F0; }}
    .lang-pct {{ font-family: {FONT_MONO}; font-size: 12px; fill: #94A3B8; }}
    .live-txt {{ font-family: {FONT_MONO}; font-size: 11px; fill: #10B981; font-weight: 600; }}
    @keyframes pulseLive {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.35; }}
    }}
    .live-dot {{ animation: pulseLive 2s ease-in-out infinite; }}
    """

    body = f"""
  <g clip-path="url(#telClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="310" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="310" fill="#060A14" fill-opacity="0.82" />

    <!-- Header bar -->
    <text x="28" y="34" class="sec-hdr">LIVE GITHUB TELEMETRY</text>
    <circle class="live-dot" cx="894" cy="30" r="4" fill="#10B981" />
    <text x="905" y="34" class="live-txt">AUTO-SYNCED</text>
    <line x1="28" y1="48" x2="972" y2="48" stroke="#1E293B" stroke-width="1" />

    <!-- Column 1: KPI Cards -->
    <g transform="translate(28, 66)">
      <rect x="0" y="0" width="272" height="68" rx="12" fill="#0B1120" fill-opacity="0.86" stroke="#1E293B" />
      <text x="18" y="34" class="kpi-num">{esc(yearly)}</text>
      <text x="18" y="54" class="kpi-sub">12M CONTRIBUTIONS • {esc(prs)} PRs</text>

      <rect x="0" y="80" width="272" height="68" rx="12" fill="#0B1120" fill-opacity="0.86" stroke="#1E293B" />
      <text x="18" y="114" class="kpi-num">{esc(total_repos)}</text>
      <text x="18" y="134" class="kpi-sub">{esc(pub)} PUBLIC • {esc(priv)} PRIVATE REPOS</text>

      <rect x="0" y="160" width="272" height="68" rx="12" fill="#0B1120" fill-opacity="0.86" stroke="#1E293B" />
      <text x="18" y="194" class="kpi-num">{esc(streak)}d</text>
      <text x="18" y="214" class="kpi-sub">PEAK CONTRIBUTION STREAK</text>
    </g>

    <!-- Column 2: Top Languages -->
    <text x="334" y="66" class="sec-hdr">LANGUAGE FOOTPRINT</text>
    {''.join(lang_bars)}

    <!-- Column 3: 16-Week Momentum Sparkline -->
    <text x="668" y="66" class="sec-hdr">16-WEEK VELOCITY</text>
    <rect x="652" y="80" width="320" height="176" rx="12" fill="#0B1120" fill-opacity="0.72" stroke="#1E293B" />
    {''.join(spark_bars)}
    <text x="668" y="276" class="kpi-sub">16 weeks ago</text>
    <text x="968" y="276" text-anchor="end" class="kpi-sub">This week</text>

    <rect x="0.75" y="0.75" width="998.5" height="308.5" rx="15.5" stroke="#1E293B" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 310, css, body, defs)
