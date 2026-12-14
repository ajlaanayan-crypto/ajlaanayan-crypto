"""Playable live Tic-Tac-Toe arena SVG components (dual-theme, zero pills)."""

from .svg_utils import FONT_MONO, FONT_SANS, THEMES, esc, img_to_data_uri, wrap_svg


def render_game_banner(game_state: dict, bg_path: str, theme: str = "dark") -> str:
    """Render a 1000x110 arena header with live scoreboard and turn status."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    scores = game_state.get("scores", {"X": 0, "O": 0, "draws": 0})
    status = game_state.get("status", "playing")
    last_player = game_state.get("last_player", "Open Match")

    if status == "X_won":
        msg = "YOU WIN  ·  CLICK NEW MATCH TO PLAY AGAIN"
        msg_color = t["emerald"]
    elif status == "O_won":
        msg = "MINIMAX AI WINS  ·  CLICK NEW MATCH FOR REMATCH"
        msg_color = t["accent_soft"]
    elif status == "draw":
        msg = "DRAW MATCH  ·  CLICK NEW MATCH TO PLAY AGAIN"
        msg_color = t["ink_2"]
    else:
        msg = "YOUR TURN (X)  ·  CLICK ANY EMPTY CELL ON THE BOARD BELOW"
        msg_color = t["ink"]

    defs = """
    <clipPath id="gmClip">
      <rect x="0" y="0" width="1000" height="110" rx="12" />
    </clipPath>
    """

    css = f"""
    .kicker {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.5px; }}
    .status {{ font-family: {FONT_SANS}; font-size: 18px; font-weight: 700; fill: {msg_color}; letter-spacing: -0.2px; }}
    .sub {{ font-family: {FONT_MONO}; font-size: 11.5px; fill: {t['muted']}; }}
    .sc-val {{ font-family: {FONT_SANS}; font-size: 22px; font-weight: 800; fill: {t['ink']}; }}
    .sc-lbl {{ font-family: {FONT_MONO}; font-size: 10px; font-weight: 600; fill: {t['muted']}; letter-spacing: 1px; }}
    """

    body = f"""
  <g clip-path="url(#gmClip)">
    <image href="{bg_uri}" x="0" y="0" width="1000" height="110" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="1000" height="110" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />

    <text x="28" y="32" class="kicker">LIVE INTERACTIVE ARENA  ·  TIC-TAC-TOE VS MINIMAX AI</text>
    <text x="28" y="62" class="status">{esc(msg)}</text>
    <text x="28" y="86" class="sub">Last move: {esc(last_player)}  ·  1-click GitHub Issue move</text>

    <g transform="translate(690, 48)">
      <text x="0" y="0" class="sc-val">{esc(scores.get('X', 0))}</text>
      <text x="0" y="18" class="sc-lbl">PLAYER (X)</text>

      <text x="108" y="0" class="sc-val">{esc(scores.get('draws', 0))}</text>
      <text x="108" y="18" class="sc-lbl">DRAWS</text>

      <text x="196" y="0" class="sc-val">{esc(scores.get('O', 0))}</text>
      <text x="196" y="18" class="sc-lbl">AI (O)</text>
    </g>

    <rect x="0.75" y="0.75" width="998.5" height="108.5" rx="11.5" stroke="{t['border']}" stroke-width="1.5" />
  </g>
    """
    return wrap_svg(1000, 110, css, body, defs)


def render_game_cell(idx: int, value: str, is_win: bool, bg_path: str, theme: str = "dark") -> str:
    """Render an individual 112x112 clickable game cell SVG."""
    t = THEMES[theme]
    bg_uri = img_to_data_uri(bg_path)
    border = t["emerald"] if is_win else t["border"]
    stroke_w = "2" if is_win else "1.2"

    defs = """
    <clipPath id="cellClip">
      <rect x="0" y="0" width="112" height="112" rx="10" />
    </clipPath>
    """

    css = f"""
    .coord {{ font-family: {FONT_MONO}; font-size: 9.5px; fill: {t['muted']}; opacity: 0.55; }}
    @keyframes strokeDraw {{
      from {{ stroke-dashoffset: 90; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes ringDraw {{
      from {{ stroke-dashoffset: 170; }}
      to {{ stroke-dashoffset: 0; }}
    }}
    @keyframes idleHint {{
      0%, 100% {{ opacity: 0.22; }}
      50% {{ opacity: 0.55; }}
    }}
    .x-stroke {{ stroke-dasharray: 90; animation: strokeDraw 0.6s ease forwards; }}
    .o-ring {{ stroke-dasharray: 170; animation: ringDraw 0.65s ease forwards; }}
    .hint {{ animation: idleHint 3.2s ease-in-out infinite; }}
    """

    if value == "X":
        glyph = f"""
        <line class="x-stroke" x1="34" y1="34" x2="78" y2="78" stroke="{t['ink']}" stroke-width="5" stroke-linecap="round" />
        <line class="x-stroke" x1="78" y1="34" x2="34" y2="78" stroke="{t['ink']}" stroke-width="5" stroke-linecap="round" />
        """
    elif value == "O":
        glyph = f"""
        <circle class="o-ring" cx="56" cy="56" r="24" stroke="{t['accent_soft']}" stroke-width="5" fill="none" />
        """
    else:
        glyph = f"""
        <g class="hint">
          <line x1="48" y1="56" x2="64" y2="56" stroke="{t['muted']}" stroke-width="1.6" stroke-linecap="round" />
          <line x1="56" y1="48" x2="56" y2="64" stroke="{t['muted']}" stroke-width="1.6" stroke-linecap="round" />
        </g>
        <text x="12" y="100" class="coord">0{idx + 1}</text>
        """

    body = f"""
  <g clip-path="url(#cellClip)">
    <image href="{bg_uri}" x="0" y="0" width="112" height="112" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="0" width="112" height="112" fill="{t['surface']}" fill-opacity="{t['panel_overlay']}" />
    {glyph}
    <rect x="0.75" y="0.75" width="110.5" height="110.5" rx="9.5" stroke="{border}" stroke-width="{stroke_w}" />
  </g>
    """
    return wrap_svg(112, 112, css, body, defs)


def render_game_reset(theme: str = "dark") -> str:
    """Render a minimal frameless New Match / Reset link SVG."""
    t = THEMES[theme]
    css = f"""
    .lbl {{ font-family: {FONT_MONO}; font-size: 11px; font-weight: 700; fill: {t['muted']}; letter-spacing: 1.4px; }}
    """
    body = """
  <text x="75" y="19" text-anchor="middle" class="lbl">↻  NEW MATCH</text>
    """
    return wrap_svg(150, 28, css, body)
