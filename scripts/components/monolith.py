"""Unified dual-theme (light & dark) luxury minimal animated GitHub profile SVG."""

from __future__ import annotations

import math
import textwrap

from .icons import render_icon
from .svg_utils import FONT_MONO, FONT_SANS, LANG_COLORS, LANG_ICON_KEYS, THEMES, esc, wrap_svg

WIDTH = 880
HEIGHT = 1052
PAD_X = 44
CONTENT_W = WIDTH - (PAD_X * 2)  # 792

STACK_MATRIX = [
    ("TypeScript", "typescript"),
    ("Python", "python"),
    ("Swift", "swift"),
    ("Kotlin", "kotlin"),
    ("Next.js", "nextdotjs"),
    ("React", "react"),
    ("Vue.js", "vuedotjs"),
    ("FastAPI", "fastapi"),
    ("Node.js", "nodedotjs"),
    ("PyTorch", "pytorch"),
    ("OpenCV", "opencv"),
    ("PostgreSQL", "postgresql"),
    ("Firebase", "firebase"),
    ("Docker", "docker"),
    ("Mapbox", "mapbox"),
]


def _smooth_spline_path(pts: list[tuple[float, float]], y_min: float, y_max: float) -> str:
    """Build a clamped Catmull-Rom cubic Bezier SVG path string."""
    if not pts:
        return ""
    if len(pts) == 1:
        return f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"

    parts = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    n = len(pts)
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(n - 1, i + 2)]
        cp1x = p1[0] + (p2[0] - p0[0]) / 6.0
        cp1y = max(y_min, min(y_max, p1[1] + (p2[1] - p0[1]) / 6.0))
        cp2x = p2[0] - (p3[0] - p1[0]) / 6.0
        cp2y = max(y_min, min(y_max, p2[1] - (p3[1] - p1[1]) / 6.0))
        parts.append(f"C {cp1x:.2f} {cp1y:.2f}, {cp2x:.2f} {cp2y:.2f}, {p2[0]:.2f} {p2[1]:.2f}")
    return " ".join(parts)


def _build_abstract_field(t: dict) -> str:
    """Render precision parametric silk contours and restrained radial luminance."""
    ribbons = []
    count = 16
    for i in range(count):
        k = i / (count - 1)
        x0 = 330 + i * 24
        y0 = -16
        c1x = 460 + i * 16 + math.sin(k * math.pi) * 28
        c1y = 95 + i * 4.5
        c2x = 640 + i * 11
        c2y = 22 + i * 8.5 + math.cos(k * 2.1) * 14
        x1 = 910
        y1 = 112 + i * 7.8
        is_hi = i in (3, 7, 11)
        stroke = "url(#accentGrad)" if is_hi else t["spline_dim"]
        op = f"{0.36 + (0.12 * math.sin(k * math.pi)):.2f}" if is_hi else f"{0.44 - k * 0.18:.2f}"
        sw = "1.25" if is_hi else "0.85"
        cls = "ribbon-flow" if i == 7 else ("ribbon-flow-slow" if i == 11 else "")
        ribbons.append(
            f'<path d="M {x0:.1f} {y0:.1f} C {c1x:.1f} {c1y:.1f}, {c2x:.1f} {c2y:.1f}, {x1:.1f} {y1:.1f}" '
            f'stroke="{stroke}" stroke-width="{sw}" stroke-opacity="{op}" class="{cls}" />'
        )

    arcs = (
        f'<circle cx="812" cy="54" r="148" stroke="{t["hairline"]}" stroke-width="0.75" stroke-opacity="0.55" />'
        f'<circle cx="812" cy="54" r="218" stroke="{t["hairline"]}" stroke-width="0.75" stroke-opacity="0.38" stroke-dasharray="4 6" class="orbit-spin" />'
        f'<circle cx="812" cy="54" r="288" stroke="{t["hairline"]}" stroke-width="0.65" stroke-opacity="0.25" />'
    )

    return (
        f'<g clip-path="url(#headerClip)">'
        f'<ellipse cx="740" cy="42" rx="340" ry="185" fill="url(#heroRadial)" />'
        f'{arcs}'
        f'<g class="ribbon-drift">{"".join(ribbons)}</g>'
        f'</g>'
    )


def _build_header(t: dict, stats: dict) -> str:
    """Render top identity, headline, subtitle, and flush 4-column metric bar."""
    total_repos = stats.get("total_repos", 58)
    pub = stats.get("public_repos", 30)
    priv = stats.get("private_repos", 28)
    yearly = stats.get("yearly_contributions", 637)
    prs = stats.get("total_prs", 4)
    lang_count = max(len(stats.get("languages", [])), 8)

    kpis = [
        (str(total_repos), "REPOSITORIES", f"{pub} public · {priv} private"),
        (f"{yearly:,}", "CONTRIBUTIONS", f"{prs} pull requests · 12m"),
        ("SIH '26 · Forge", "HACKATHONS", "Satellite AI · Multi-Agent"),
        (f"{lang_count}+", "CORE STACKS", "Swift · Kotlin · TS · Python"),
    ]

    kpi_parts = []
    col_w = CONTENT_W / 4.0  # 198px
    for idx, (val, label, sub) in enumerate(kpis):
        x = PAD_X + idx * col_w
        if idx > 0:
            kpi_parts.append(
                f'<line x1="{x:.1f}" y1="152" x2="{x:.1f}" y2="200" stroke="{t["hairline"]}" stroke-width="1" />'
            )
        tx = x if idx == 0 else x + 18
        val_cls = "kpi-val-sm" if len(val) > 8 else "kpi-val"
        kpi_parts.append(
            f'<text x="{tx:.1f}" y="170" class="{val_cls}">{esc(val)}</text>'
            f'<text x="{tx:.1f}" y="186" class="kpi-lbl">{esc(label)}</text>'
            f'<text x="{tx:.1f}" y="200" class="kpi-sub">{esc(sub)}</text>'
        )

    return f"""
    <!-- Top Identity Row -->
    <circle cx="{PAD_X + 4}" cy="35" r="3.2" fill="{t['emerald']}" />
    <circle cx="{PAD_X + 4}" cy="35" r="3.2" stroke="{t['emerald']}" stroke-width="1" fill="none">
      <animate attributeName="r" values="3.2;9.5" dur="2.6s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.75;0" dur="2.6s" repeatCount="indefinite" />
    </circle>
    <text x="{PAD_X + 16}" y="39" class="kicker">SYSTEMS ARCHITECTURE · APPLIED AI</text>
    <text x="{WIDTH - PAD_X}" y="39" text-anchor="end" class="kicker-muted">INDIA · @AJLAANAYAN-CRYPTO</text>

    <!-- Editorial Display Header -->
    <text x="{PAD_X}" y="88" class="hero-title">Mohammad Ayan</text>
    <text x="{PAD_X}" y="115" class="hero-sub">Building native Apple &amp; Kotlin apps, real-time web systems, and geospatial AI.</text>

    <!-- Flush Architectural KPI Strip -->
    <line x1="{PAD_X}" y1="142" x2="{WIDTH - PAD_X}" y2="142" stroke="{t['hairline']}" stroke-width="1" />
    <line x1="{PAD_X}" y1="142" x2="260" y2="142" stroke="{t['accent']}" stroke-width="1.2" stroke-opacity="0.75" class="scan-line" />
    {''.join(kpi_parts)}
    <line x1="{PAD_X}" y1="212" x2="{WIDTH - PAD_X}" y2="212" stroke="{t['hairline']}" stroke-width="1" />
    """


def _build_work_grid(t: dict, theme: str, featured: list[dict]) -> str:
    """Render the unified 2x3 Selected Work architectural grid with zero floating boxes."""
    grid_x = PAD_X
    grid_y = 254
    col_w = CONTENT_W / 2.0  # 396
    row_h = 124
    rows = 3
    grid_h = row_h * rows  # 372

    cells = []
    for idx, item in enumerate(featured[:6]):
        row = idx // 2
        col = idx % 2
        cx = grid_x + col * col_w
        cy = grid_y + row * row_h

        icons = item.get("icons", [])[:4]
        icon_svg = []
        right_edge = cx + col_w - 20
        for j, icon_key in enumerate(reversed(icons)):
            ix = right_edge - 15 - j * 21
            icon_svg.append(render_icon(icon_key, ix, cy + 14, size=15, theme=theme))

        desc = item.get("description") or item.get("fallback_desc", "")
        wrapped = textwrap.wrap(desc, width=49)
        line1 = wrapped[0] if len(wrapped) > 0 else ""
        line2 = wrapped[1] if len(wrapped) > 1 else ""
        if len(wrapped) > 2:
            line2 = line2[:46].rstrip() + "..."

        primary_lang = item.get("language", "TypeScript")
        primary_key = LANG_ICON_KEYS.get(primary_lang, "typescript")
        stack_str = f"{primary_lang} · {item.get('stack', '')}" if item.get("stack") else primary_lang
        stars = int(item.get("stars", 0))
        if stars > 0:
            right_meta_svg = f'<text x="{cx + col_w - 20:.1f}" y="{cy + 108:.1f}" text-anchor="end" class="proj-meta">★ {stars}</text>'
        else:
            ax = cx + col_w - 28.0
            ay = cy + 100.0
            right_meta_svg = (
                f'<path d="M {ax:.1f} {ay + 7:.1f} L {ax + 7:.1f} {ay:.1f} M {ax + 2.2:.1f} {ay:.1f} H {ax + 7:.1f} V {ay + 4.8:.1f}" '
                f'stroke="{t["muted"]}" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round" />'
            )

        cells.append(
            f'<g>'
            f'<text x="{cx + 20:.1f}" y="{cy + 25:.1f}"><tspan class="idx-num">{idx + 1:02d}</tspan><tspan class="idx-domain">  ·  {esc(item.get("domain", ""))}</tspan></text>'
            + "".join(icon_svg)
            + f'<text x="{cx + 20:.1f}" y="{cy + 50:.1f}" class="proj-title">{esc(item["title"])}</text>'
            + f'<text x="{cx + 20:.1f}" y="{cy + 70:.1f}" class="proj-desc">{esc(line1)}</text>'
            + (f'<text x="{cx + 20:.1f}" y="{cy + 86:.1f}" class="proj-desc">{esc(line2)}</text>' if line2 else "")
            + render_icon(primary_key, cx + 20, cy + 97, size=13, theme=theme)
            + f'<text x="{cx + 39:.1f}" y="{cy + 108:.1f}" class="proj-stack">{esc(stack_str)}</text>'
            + right_meta_svg
            + "</g>"
        )

    dividers = [
        f'<line x1="{grid_x + col_w:.1f}" y1="{grid_y}" x2="{grid_x + col_w:.1f}" y2="{grid_y + grid_h}" stroke="{t["hairline"]}" stroke-width="1" />'
    ]
    for r in range(1, rows):
        ry = grid_y + r * row_h
        dividers.append(
            f'<line x1="{grid_x}" y1="{ry}" x2="{grid_x + CONTENT_W}" y2="{ry}" stroke="{t["hairline"]}" stroke-width="1" />'
        )

    return f"""
    <!-- Section 01: Selected Work -->
    <text x="{PAD_X}" y="238"><tspan class="sec-idx">01</tspan><tspan class="sec-hdr">   SELECTED WORK</tspan></text>
    <text x="{WIDTH - PAD_X}" y="238" text-anchor="end" class="sec-sub">Public Flagships · 6 Repositories</text>

    <rect x="{grid_x}" y="{grid_y}" width="{CONTENT_W}" height="{grid_h}" rx="10" fill="{t['canvas_alt']}" fill-opacity="0.55" stroke="{t['hairline']}" stroke-width="1" />
    {''.join(dividers)}
    {''.join(cells)}
    """


def _build_stack_and_languages(t: dict, theme: str, stats: dict) -> str:
    """Render top 5 languages (left) and 3x5 engineering stack grid (right), baseline-aligned."""
    top_y = 656
    row_start = 684
    row_step = 30

    langs = stats.get("languages", [])[:5]
    max_lang = max((x["count"] for x in langs), default=1)
    total_lang = sum(x["count"] for x in langs) or 1

    lang_rows = []
    bar_max_w = 370
    for i, item in enumerate(langs):
        name = item["name"]
        cnt = item["count"]
        pct = round(cnt * 100 / total_lang)
        bw = max(24, round((cnt / max_lang) * bar_max_w))
        ry = row_start + i * row_step
        color = LANG_COLORS.get(name, t["accent"])
        icon_key = LANG_ICON_KEYS.get(name, "typescript")
        delay = f"{0.12 + i * 0.1:.2f}s"

        lang_rows.append(
            f'<g>'
            + render_icon(icon_key, PAD_X, ry - 11.5, size=14, theme=theme)
            + f'<text x="{PAD_X + 22}" y="{ry}" class="lang-name">{esc(name)}</text>'
            + f'<text x="{PAD_X + bar_max_w}" y="{ry}" text-anchor="end" class="lang-pct">{pct}%</text>'
            + f'<rect x="{PAD_X}" y="{ry + 6}" width="{bar_max_w}" height="3.5" rx="1.75" fill="{t["track"]}" />'
            + f'<rect x="{PAD_X}" y="{ry + 6}" width="{bw}" height="3.5" rx="1.75" fill="{esc(color)}">'
            + f'<animate attributeName="width" from="0" to="{bw}" dur="0.85s" begin="{delay}" fill="freeze" />'
            + "</rect></g>"
        )

    stack_x0 = 466
    stack_col_w = 126
    stack_cells = []
    for idx, (label, icon_key) in enumerate(STACK_MATRIX):
        r = idx // 3
        c = idx % 3
        sx = stack_x0 + c * stack_col_w
        sy = row_start + r * row_step
        stack_cells.append(
            render_icon(icon_key, sx, sy - 11.5, size=15, theme=theme)
            + f'<text x="{sx + 22}" y="{sy}" class="stack-lbl">{esc(label)}</text>'
        )

    return f"""
    <!-- Section 02 & 03: Languages & Stack -->
    <text x="{PAD_X}" y="{top_y}"><tspan class="sec-idx">02</tspan><tspan class="sec-hdr">   LANGUAGE SHARE</tspan></text>

    <line x1="440" y1="646" x2="440" y2="824" stroke="{t['hairline']}" stroke-width="1" />

    <text x="466" y="{top_y}"><tspan class="sec-idx">03</tspan><tspan class="sec-hdr">   ENGINEERING STACK</tspan></text>

    {''.join(lang_rows)}
    {''.join(stack_cells)}
    """


def _build_momentum_and_footer(t: dict, stats: dict) -> str:
    """Render 16-week animated commit velocity spline + minimal editorial colophon."""
    weekly = list(stats.get("weekly_totals", [2, 35, 0, 0, 108, 2, 0, 2, 7, 25, 1, 0, 14, 22, 26, 36])[-16:])
    if not weekly:
        weekly = [0] * 16
    total_w = sum(weekly)
    peak_w = max(weekly)
    denom = max(peak_w, 1)

    y_top = 890.0
    y_bot = 958.0
    chart_h = y_bot - y_top
    pts: list[tuple[float, float]] = []
    bars = []

    n = len(weekly)
    step_x = CONTENT_W / max(n - 1, 1)
    for i, val in enumerate(weekly):
        px = PAD_X + i * step_x
        bh = (val / denom) * chart_h
        py = y_bot - bh
        pts.append((px, py))

        if val > 0:
            bar_x = px - 4 if 0 < i < n - 1 else (px if i == 0 else px - 8)
            is_recent = i >= n - 3
            b_fill = t["bar_hi"] if is_recent else t["bar_dim"]
            b_op = "0.28" if is_recent else "0.22"
            bars.append(
                f'<rect x="{bar_x:.1f}" y="{max(y_top, py):.1f}" width="8" height="{max(3.0, bh):.1f}" rx="2" '
                f'fill="{b_fill}" fill-opacity="{b_op}" />'
            )

    spline_d = _smooth_spline_path(pts, y_top - 4, y_bot)
    area_d = f"{spline_d} L {pts[-1][0]:.2f} {y_bot:.2f} L {pts[0][0]:.2f} {y_bot:.2f} Z"
    last_x, last_y = pts[-1]
    updated = stats.get("updated_date", "2026-12-15")

    return f"""
    <!-- Section 04: Commit Velocity -->
    <line x1="{PAD_X}" y1="842" x2="{WIDTH - PAD_X}" y2="842" stroke="{t['hairline']}" stroke-width="1" />
    <text x="{PAD_X}" y="868"><tspan class="sec-idx">04</tspan><tspan class="sec-hdr">   COMMIT MOMENTUM (16 WEEKS)</tspan></text>
    <text x="{WIDTH - PAD_X}" y="868" text-anchor="end" class="sec-sub">{total_w} commits · {peak_w}/wk peak</text>

    <line x1="{PAD_X}" y1="{y_bot}" x2="{WIDTH - PAD_X}" y2="{y_bot}" stroke="{t['hairline']}" stroke-width="1" />
    {''.join(bars)}
    <path d="{area_d}" fill="url(#areaGrad)" />
    <path d="{spline_d}" stroke="{t['accent']}" stroke-width="1.65" stroke-opacity="0.88" stroke-linecap="round" stroke-linejoin="round" />
    <path d="{spline_d}" stroke="{t['ink']}" stroke-width="2.0" stroke-opacity="0.55" stroke-linecap="round" class="curve-pulse" />
    <circle cx="{last_x:.2f}" cy="{last_y:.2f}" r="3.4" fill="{t['accent']}" />
    <circle cx="{last_x:.2f}" cy="{last_y:.2f}" r="3.4" stroke="{t['accent']}" stroke-width="1" fill="none">
      <animate attributeName="r" values="3.4;10.5" dur="2.4s" repeatCount="indefinite" />
      <animate attributeName="opacity" values="0.72;0" dur="2.4s" repeatCount="indefinite" />
    </circle>

    <text x="{PAD_X}" y="975" class="axis-lbl">16 weeks ago</text>
    <text x="{WIDTH - PAD_X}" y="975" text-anchor="end" class="axis-lbl">This week</text>

    <!-- Colophon -->
    <line x1="{PAD_X}" y1="996" x2="{WIDTH - PAD_X}" y2="996" stroke="{t['hairline']}" stroke-width="1" />
    <text x="{PAD_X}" y="1024"><tspan class="colophon-name">Mohammad Ayan</tspan><tspan class="colophon-meta">  ·  B.Tech CSE  ·  Systems &amp; Applied AI</tspan></text>
    <text x="{WIDTH - PAD_X}" y="1024" text-anchor="end" class="colophon-mono">ajlaan.ayan@gmail.com  ·  @ajlaanayan-crypto  ·  {esc(updated)}</text>
    """


def render_profile_monolith(stats: dict, featured: list[dict], theme: str = "dark") -> str:
    """Render a complete 880x1052 single-canvas dual-theme architectural profile SVG."""
    t = THEMES[theme]

    defs = f"""
    <clipPath id="frameClip">
      <rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" rx="16" />
    </clipPath>
    <clipPath id="headerClip">
      <rect x="0" y="0" width="{WIDTH}" height="220" />
    </clipPath>
    <radialGradient id="heroRadial" cx="50%" cy="40%" r="55%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="0.11" />
      <stop offset="55%" stop-color="{t['glow_b']}" stop-opacity="0.04" />
      <stop offset="100%" stop-color="{t['canvas']}" stop-opacity="0" />
    </radialGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t['glow_a']}" stop-opacity="0.1" />
      <stop offset="50%" stop-color="{t['glow_a']}" stop-opacity="0.95" />
      <stop offset="100%" stop-color="{t['glow_b']}" stop-opacity="0.2" />
    </linearGradient>
    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['accent']}" stop-opacity="0.18" />
      <stop offset="100%" stop-color="{t['accent']}" stop-opacity="0.01" />
    </linearGradient>
    """

    css = f"""
    .kicker {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['ink']}; letter-spacing: 1.5px; }}
    .kicker-muted {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 500; fill: {t['muted']}; letter-spacing: 0.9px; }}
    .hero-title {{ font-family: {FONT_SANS}; font-size: 38px; font-weight: 700; fill: {t['ink']}; letter-spacing: -1.2px; }}
    .hero-sub {{ font-family: {FONT_SANS}; font-size: 14.5px; font-weight: 400; fill: {t['ink_2']}; letter-spacing: -0.1px; }}
    .kpi-val {{ font-family: {FONT_SANS}; font-size: 21px; font-weight: 700; fill: {t['ink']}; letter-spacing: -0.5px; }}
    .kpi-val-sm {{ font-family: {FONT_SANS}; font-size: 18px; font-weight: 700; fill: {t['ink']}; letter-spacing: -0.4px; }}
    .kpi-lbl {{ font-family: {FONT_MONO}; font-size: 10px; font-weight: 600; fill: {t['muted']}; letter-spacing: 1.1px; }}
    .kpi-sub {{ font-family: {FONT_SANS}; font-size: 11.5px; font-weight: 400; fill: {t['ink_2']}; }}
    .sec-idx {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['accent']}; }}
    .sec-hdr {{ font-family: {FONT_SANS}; font-size: 11.5px; font-weight: 700; fill: {t['ink']}; letter-spacing: 1.2px; }}
    .sec-sub {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 500; fill: {t['muted']}; }}
    .idx-num {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['accent']}; }}
    .idx-domain {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 500; fill: {t['muted']}; letter-spacing: 0.5px; }}
    .proj-title {{ font-family: {FONT_SANS}; font-size: 16.5px; font-weight: 700; fill: {t['ink']}; letter-spacing: -0.35px; }}
    .proj-desc {{ font-family: {FONT_SANS}; font-size: 12.2px; font-weight: 400; fill: {t['ink_2']}; }}
    .proj-stack {{ font-family: {FONT_SANS}; font-size: 11.5px; font-weight: 500; fill: {t['muted']}; }}
    .proj-meta {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 500; fill: {t['muted']}; }}
    .lang-name {{ font-family: {FONT_SANS}; font-size: 12.5px; font-weight: 600; fill: {t['ink']}; }}
    .lang-pct {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 600; fill: {t['muted']}; }}
    .stack-lbl {{ font-family: {FONT_SANS}; font-size: 12.2px; font-weight: 500; fill: {t['ink_2']}; }}
    .axis-lbl {{ font-family: {FONT_MONO}; font-size: 10px; font-weight: 500; fill: {t['muted']}; }}
    .colophon-name {{ font-family: {FONT_SANS}; font-size: 12px; font-weight: 600; fill: {t['ink']}; }}
    .colophon-meta {{ font-family: {FONT_SANS}; font-size: 12px; font-weight: 400; fill: {t['muted']}; }}
    .colophon-mono {{ font-family: {FONT_MONO}; font-size: 10.5px; font-weight: 500; fill: {t['muted']}; }}

    @keyframes driftY {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-4px); }}
    }}
    @keyframes flowDash {{
      from {{ stroke-dashoffset: 240; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes spinOrbit {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes scanSweep {{
      0%, 100% {{ opacity: 0.35; transform: translateX(0px); }}
      50% {{ opacity: 0.9; transform: translateX(576px); }}
    }}
    @keyframes pulseSignal {{
      from {{ stroke-dasharray: 56 980; stroke-dashoffset: 1036; }}
      to {{ stroke-dasharray: 56 980; stroke-dashoffset: 0; }}
    }}

    .ribbon-drift {{ animation: driftY 11s ease-in-out infinite; }}
    .ribbon-flow {{ stroke-dasharray: 120 120; animation: flowDash 12s linear infinite; }}
    .ribbon-flow-slow {{ stroke-dasharray: 90 150; animation: flowDash 18s linear infinite reverse; }}
    .orbit-spin {{ transform-origin: 812px 54px; animation: spinOrbit 90s linear infinite; }}
    .scan-line {{ animation: scanSweep 9s ease-in-out infinite; }}
    .curve-pulse {{ animation: pulseSignal 4.2s linear infinite; }}
    """

    body = f"""
  <g clip-path="url(#frameClip)">
    <rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}" fill="{t['canvas']}" />
    {_build_abstract_field(t)}
    {_build_header(t, stats)}
    {_build_work_grid(t, theme, featured)}
    {_build_stack_and_languages(t, theme, stats)}
    {_build_momentum_and_footer(t, stats)}
    <rect x="0.75" y="0.75" width="{WIDTH - 1.5}" height="{HEIGHT - 1.5}" rx="15.5" stroke="{t['hairline_strong']}" stroke-width="1.2" />
  </g>
    """
    return wrap_svg(WIDTH, HEIGHT, css, body, defs)
