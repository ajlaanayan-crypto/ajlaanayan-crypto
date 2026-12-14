"""Animated hero banner component with embedded generated dark architectural artwork."""

from .svg_utils import FONT_MONO, FONT_SANS, esc, img_to_data_uri, wrap_svg


def render_hero_banner(stats: dict, bg_path: str) -> str:
    """Render the animated 1200x360 hero banner SVG with custom generated background."""
    bg_uri = img_to_data_uri(bg_path)
    total_repos = stats.get("total_repos", 58)
    contributions = stats.get("yearly_contributions", 628)
    top_langs = len(stats.get("languages", [])) or 8

    defs = f"""
    <clipPath id="heroClip">
      <rect x="0" y="0" width="1200" height="360" rx="18" />
    </clipPath>
    <linearGradient id="leftScrim" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#050811" stop-opacity="0.80" />
      <stop offset="48%" stop-color="#060A15" stop-opacity="0.45" />
      <stop offset="82%" stop-color="#060A15" stop-opacity="0.06" />
      <stop offset="100%" stop-color="#060A15" stop-opacity="0.04" />
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22D3EE" />
      <stop offset="55%" stop-color="#6366F1" />
      <stop offset="100%" stop-color="#A855F7" />
    </linearGradient>
    <linearGradient id="scanGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0" />
      <stop offset="50%" stop-color="#22D3EE" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#6366F1" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="borderGlow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22D3EE" stop-opacity="0.45" />
      <stop offset="50%" stop-color="#6366F1" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#94A3B8" stop-opacity="0.12" />
    </linearGradient>
    """

    css = f"""
    .title {{ font-family: {FONT_SANS}; font-size: 54px; font-weight: 800; fill: #F8FAFC; letter-spacing: -1.2px; }}
    .eyebrow {{ font-family: {FONT_MONO}; font-size: 13px; font-weight: 600; fill: #94A3B8; letter-spacing: 1.6px; }}
    .role {{ font-family: {FONT_MONO}; font-size: 19px; font-weight: 500; fill: #22D3EE; }}
    .sub {{ font-family: {FONT_SANS}; font-size: 16px; font-weight: 400; fill: #CBD5E1; }}
    .hud-val {{ font-family: {FONT_MONO}; font-size: 14px; font-weight: 700; fill: #F8FAFC; }}
    .hud-lbl {{ font-family: {FONT_MONO}; font-size: 12px; font-weight: 500; fill: #94A3B8; }}

    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; transform: scale(1); }}
      50% {{ opacity: 0.45; transform: scale(1.35); }}
    }}
    @keyframes sweep {{
      0% {{ transform: translateX(-320px); }}
      100% {{ transform: translateX(1320px); }}
    }}
    @keyframes barBreathe {{
      0%, 100% {{ opacity: 0.85; width: 140px; }}
      50% {{ opacity: 1; width: 210px; }}
    }}
    @keyframes floatSlow {{
      0%, 100% {{ transform: translateY(0px); }}
      50% {{ transform: translateY(-7px); }}
    }}
    @keyframes role1 {{ 0%, 21% {{ opacity: 1; transform: translateY(0px); }} 25%, 96% {{ opacity: 0; transform: translateY(8px); }} 100% {{ opacity: 1; transform: translateY(0px); }} }}
    @keyframes role2 {{ 0%, 22% {{ opacity: 0; transform: translateY(8px); }} 26%, 46% {{ opacity: 1; transform: translateY(0px); }} 50%, 100% {{ opacity: 0; transform: translateY(-6px); }} }}
    @keyframes role3 {{ 0%, 47% {{ opacity: 0; transform: translateY(8px); }} 51%, 71% {{ opacity: 1; transform: translateY(0px); }} 75%, 100% {{ opacity: 0; transform: translateY(-6px); }} }}
    @keyframes role4 {{ 0%, 72% {{ opacity: 0; transform: translateY(8px); }} 76%, 96% {{ opacity: 1; transform: translateY(0px); }} 100% {{ opacity: 0; transform: translateY(-6px); }} }}

    .dot-live {{ transform-box: fill-box; transform-origin: center; animation: pulseDot 2.2s ease-in-out infinite; }}
    .scan {{ animation: sweep 7.5s linear infinite; }}
    .accent-bar {{ animation: barBreathe 4.2s ease-in-out infinite; }}
    .orbit-group {{ animation: floatSlow 6s ease-in-out infinite; }}
    .r1 {{ animation: role1 14s ease-in-out infinite; }}
    .r2 {{ animation: role2 14s ease-in-out infinite; }}
    .r3 {{ animation: role3 14s ease-in-out infinite; }}
    .r4 {{ animation: role4 14s ease-in-out infinite; }}
    """

    body = f"""
  <g clip-path="url(#heroClip)">
    <image href="{bg_uri}" x="0" y="0" width="1200" height="360" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1200" height="360" fill="url(#leftScrim)" />

    <!-- Subtle animated scan-beam across glass -->
    <rect class="scan" x="0" y="0" width="260" height="360" fill="url(#scanGrad)" />

    <!-- Floating minimal orbital node graphic on right -->
    <g class="orbit-group" opacity="0.88">
      <circle cx="1015" cy="178" r="88" stroke="#22D3EE" stroke-opacity="0.22" stroke-width="1" stroke-dasharray="4 6">
        <animateTransform attributeName="transform" type="rotate" from="0 1015 178" to="360 1015 178" dur="28s" repeatCount="indefinite" />
      </circle>
      <circle cx="1015" cy="178" r="56" stroke="#6366F1" stroke-opacity="0.34" stroke-width="1.2" stroke-dasharray="18 8">
        <animateTransform attributeName="transform" type="rotate" from="360 1015 178" to="0 1015 178" dur="18s" repeatCount="indefinite" />
      </circle>
      <circle cx="1015" cy="178" r="6" fill="#22D3EE">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="2.5s" repeatCount="indefinite" />
      </circle>
      <circle cx="1103" cy="178" r="3.5" fill="#A855F7">
        <animateTransform attributeName="transform" type="rotate" from="0 1015 178" to="360 1015 178" dur="12s" repeatCount="indefinite" />
      </circle>
    </g>

    <!-- Status eyebrow pill -->
    <rect x="52" y="46" width="396" height="28" rx="14" fill="#0F172A" fill-opacity="0.72" stroke="#22D3EE" stroke-opacity="0.28" />
    <circle class="dot-live" cx="72" cy="60" r="4.5" fill="#10B981" />
    <text x="86" y="64" class="eyebrow">IIT MADRAS • SYSTEMS &amp; AI ENGINEER</text>

    <!-- Main Identity -->
    <text x="52" y="136" class="title">Mohammad Ayan</text>
    <rect class="accent-bar" x="52" y="152" width="160" height="3.5" rx="2" fill="url(#accentGrad)" />

    <!-- Animated Role Ticker -->
    <text x="52" y="196" class="role r1">&gt;_ Distributed Systems &amp; Cloud Backend Architect</text>
    <text x="52" y="196" class="role r2">&gt;_ Native macOS / iOS (Swift) &amp; Android (KMP / Compose)</text>
    <text x="52" y="196" class="role r3">&gt;_ Applied AI, Edge Vision (YOLOv8) &amp; GenAI Pipelines</text>
    <text x="52" y="196" class="role r4">&gt;_ Shipping Minimal Products, Tools &amp; Open Source</text>

    <text x="52" y="232" class="sub">Building high-throughput microservices, native Apple &amp; Android apps, and end-to-end ML systems.</text>

    <!-- Minimal Live Telemetry Pills -->
    <g transform="translate(52, 268)">
      <rect x="0" y="0" width="178" height="44" rx="10" fill="#0B1120" fill-opacity="0.82" stroke="#1E293B" />
      <text x="16" y="20" class="hud-val">{esc(total_repos)} <tspan class="hud-lbl" dx="4">Repositories</tspan></text>
      <text x="16" y="36" class="hud-lbl">Synced &amp; Active</text>

      <rect x="192" y="0" width="214" height="44" rx="10" fill="#0B1120" fill-opacity="0.82" stroke="#1E293B" />
      <text x="208" y="20" class="hud-val">{esc(contributions)} <tspan class="hud-lbl" dx="4">Yearly Activity</tspan></text>
      <text x="208" y="36" class="hud-lbl">Commits • PRs • Private</text>

      <rect x="420" y="0" width="184" height="44" rx="10" fill="#0B1120" fill-opacity="0.82" stroke="#1E293B" />
      <text x="436" y="20" class="hud-val">{esc(top_langs)}+ <tspan class="hud-lbl" dx="4">Core Stacks</tspan></text>
      <text x="436" y="36" class="hud-lbl">Web • Mobile • ML</text>
    </g>

    <rect x="0.75" y="0.75" width="1198.5" height="358.5" rx="17.5" stroke="url(#borderGlow)" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1200, 360, css, body, defs)
