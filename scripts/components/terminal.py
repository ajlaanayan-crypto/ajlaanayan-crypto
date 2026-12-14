"""Dual-theme architectural live specification console component."""

from .icons import render_icon
from .svg_utils import FONT_MONO, THEMES, esc, img_to_data_uri, wrap_svg


def render_terminal_console(stats: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x295 live engineering console with official platform icons."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    pub = stats.get("public_repos", 30)
    priv = stats.get("private_repos", 28)
    total = stats.get("total_repos", 58)
    contribs = stats.get("yearly_contributions", 628)
    top_langs = ", ".join(item["name"] for item in stats.get("languages", [])[:4]) or "TypeScript, HTML, JavaScript, Swift"
    latest_repo = stats.get("latest_repo", "ajlaanayan-crypto")

    defs = """
    <clipPath id="termClip">
      <rect x="0" y="0" width="1000" height="295" rx="12" />
    </clipPath>
    """

    css = f"""
    .bar-title {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 600; fill: {t['muted']}; letter-spacing: 0.5px; }}
    .prompt {{ font-family: {FONT_MONO}; font-size: 13.5px; font-weight: 700; fill: {t['accent_soft']}; }}
    .cmd {{ font-family: {FONT_MONO}; font-size: 13.5px; font-weight: 700; fill: {t['ink']}; }}
    .key {{ font-family: {FONT_MONO}; font-size: 13px; font-weight: 600; fill: {t['muted']}; }}
    .val {{ font-family: {FONT_MONO}; font-size: 13px; fill: {t['ink_2']}; }}
    .ok {{ font-family: {FONT_MONO}; font-size: 13px; font-weight: 600; fill: {t['emerald']}; }}

    @keyframes fadeLine {{
      0%, 100% {{ opacity: 0.85; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes blinkCursor {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    .l1 {{ animation: fadeLine 6s ease-in-out 0s infinite; }}
    .l2 {{ animation: fadeLine 6s ease-in-out 0.8s infinite; }}
    .l3 {{ animation: fadeLine 6s ease-in-out 1.6s infinite; }}
    .cursor {{ animation: blinkCursor 1.05s steps(1) infinite; }}
    """

    body = f"""
  <g clip-path="url(#termClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="295" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="295" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <!-- Header Chrome -->
    <rect x="0" y="0" width="1000" height="38" fill="{t['surface_sub']}" fill-opacity="0.92" />
    <line x1="0" y1="38" x2="1000" y2="38" stroke="{t['border']}" stroke-width="1" />
    <circle cx="22" cy="19" r="5" fill="{t['border_strong']}" />
    <circle cx="40" cy="19" r="5" fill="{t['border_strong']}" />
    <circle cx="58" cy="19" r="5" fill="{t['border_strong']}" />
    <text x="500" y="23" text-anchor="middle" class="bar-title">ayan@iitm-box:~/Projects — workspace.spec</text>
    {render_icon("apple", 928, 12, size=14, theme=theme)}
    {render_icon("android", 950, 12, size=14, theme=theme)}
    {render_icon("github", 972, 12, size=14, theme=theme)}

    <!-- Spec Block -->
    <g class="l1">
      <text x="28" y="72" class="prompt">$</text>
      <text x="46" y="72" class="cmd">cat profile.spec</text>
      <text x="46" y="96" class="key">institution</text><text x="166" y="96" class="val">: Indian Institute of Technology Madras (BS Data Science)</text>
      <text x="46" y="118" class="key">disciplines</text><text x="166" y="118" class="val">: Distributed Systems · Native Swift/Kotlin · Applied ML</text>
    </g>

    <g class="l2">
      <text x="28" y="154" class="prompt">$</text>
      <text x="46" y="154" class="cmd">gh telemetry --sync</text>
      <text x="46" y="178" class="key">repositories</text><text x="166" y="178" class="val">: {esc(total)} total ({esc(pub)} public · {esc(priv)} private)</text>
      <text x="46" y="200" class="key">yearly_pulse</text><text x="166" y="200" class="val">: {esc(contribs)} contributions · active repo: {esc(latest_repo)}</text>
      <text x="46" y="222" class="key">primary_code</text><text x="166" y="222" class="val">: {esc(top_langs)}</text>
    </g>

    <g class="l3">
      <text x="28" y="256" class="prompt">$</text>
      <text x="46" y="256" class="cmd">./status.sh</text>
      <text x="156" y="256" class="ok">READY · Open to Systems, Apple/Android &amp; AI Collaborations</text>
    </g>

    <text x="28" y="282" class="prompt">$</text>
    <rect class="cursor" x="46" y="269" width="8.5" height="15" rx="1" fill="{t['ink']}" />

    <rect x="0.75" y="0.75" width="998.5" height="293.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 295, css, body, defs)
