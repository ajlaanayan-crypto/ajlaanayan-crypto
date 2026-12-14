"""Animated & dynamic developer terminal console SVG component."""

from .svg_utils import FONT_MONO, esc, img_to_data_uri, wrap_svg


def render_terminal_console(stats: dict, bg_path: str) -> str:
    """Render a 1000x310 animated terminal component populated with live GitHub metrics."""
    bg_uri = img_to_data_uri(bg_path)
    pub = stats.get("public_repos", 30)
    priv = stats.get("private_repos", 28)
    total = stats.get("total_repos", 58)
    contribs = stats.get("yearly_contributions", 628)
    top_langs = ", ".join(item["name"] for item in stats.get("languages", [])[:4]) or "TypeScript, Swift, Python, Kotlin"
    latest_repo = stats.get("latest_repo", "ajlaanayan-crypto")

    defs = """
    <clipPath id="termClip">
      <rect x="0" y="0" width="1000" height="310" rx="16" />
    </clipPath>
    <linearGradient id="termOverlay" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#070B14" stop-opacity="0.88" />
      <stop offset="100%" stop-color="#050811" stop-opacity="0.95" />
    </linearGradient>
    """

    css = f"""
    .bar-title {{ font-family: {FONT_MONO}; font-size: 12.5px; fill: #64748B; }}
    .prompt {{ font-family: {FONT_MONO}; font-size: 14px; font-weight: 700; fill: #22D3EE; }}
    .cmd {{ font-family: {FONT_MONO}; font-size: 14px; font-weight: 600; fill: #F8FAFC; }}
    .key {{ font-family: {FONT_MONO}; font-size: 13.5px; fill: #818CF8; }}
    .val {{ font-family: {FONT_MONO}; font-size: 13.5px; fill: #CBD5E1; }}
    .ok {{ font-family: {FONT_MONO}; font-size: 13.5px; font-weight: 600; fill: #10B981; }}

    @keyframes fadeLine {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes blinkCursor {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    .l1 {{ animation: fadeLine 8s ease-in-out 0s infinite; }}
    .l2 {{ animation: fadeLine 8s ease-in-out 0.6s infinite; }}
    .l3 {{ animation: fadeLine 8s ease-in-out 1.2s infinite; }}
    .l4 {{ animation: fadeLine 8s ease-in-out 1.8s infinite; }}
    .cursor {{ animation: blinkCursor 1.05s steps(1) infinite; }}
    """

    body = f"""
  <g clip-path="url(#termClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="310" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="310" fill="url(#termOverlay)" />

    <!-- Window Chrome -->
    <rect x="0" y="0" width="1000" height="38" fill="#0F172A" fill-opacity="0.72" />
    <line x1="0" y1="38" x2="1000" y2="38" stroke="#1E293B" stroke-width="1" />
    <circle cx="24" cy="19" r="5.5" fill="#EF4444" fill-opacity="0.88" />
    <circle cx="44" cy="19" r="5.5" fill="#F59E0B" fill-opacity="0.88" />
    <circle cx="64" cy="19" r="5.5" fill="#10B981" fill-opacity="0.88" />
    <text x="500" y="23" text-anchor="middle" class="bar-title">ayan@iitm-box:~/Projects — live-spec (zsh)</text>

    <!-- Line 1: whoami -->
    <g class="l1">
      <text x="28" y="72" class="prompt">➜</text>
      <text x="48" y="72" class="cmd">ayan --profile</text>
      <text x="48" y="96" class="key">education</text><text x="172" y="96" class="val">: IIT Madras (BS Data Science &amp; Applications)</text>
      <text x="48" y="118" class="key">focus</text><text x="172" y="118" class="val">: Distributed Systems • Native Swift/Compose • Applied AI</text>
    </g>

    <!-- Line 2: live telemetry -->
    <g class="l2">
      <text x="28" y="154" class="prompt">➜</text>
      <text x="48" y="154" class="cmd">gh telemetry --live</text>
      <text x="48" y="178" class="key">repos</text><text x="172" y="178" class="val">: {esc(total)} total ({esc(pub)} public / {esc(priv)} private)</text>
      <text x="48" y="200" class="key">activity</text><text x="172" y="200" class="val">: {esc(contribs)} contributions (12m) • latest push: {esc(latest_repo)}</text>
      <text x="48" y="222" class="key">top_langs</text><text x="172" y="222" class="val">: {esc(top_langs)}</text>
    </g>

    <!-- Line 3: status -->
    <g class="l3">
      <text x="28" y="258" class="prompt">➜</text>
      <text x="48" y="258" class="cmd">./status.sh</text>
      <text x="165" y="258" class="ok">[ONLINE] Systems, Apple/Android &amp; AI Collaborations</text>
    </g>

    <!-- Blinking prompt -->
    <g class="l4">
      <text x="28" y="286" class="prompt">➜</text>
      <rect class="cursor" x="48" y="273" width="9" height="16" rx="1.5" fill="#22D3EE" />
    </g>

    <rect x="0.75" y="0.75" width="998.5" height="308.5" rx="15.5" stroke="#1E293B" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 310, css, body, defs)
