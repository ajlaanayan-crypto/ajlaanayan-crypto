"""Shared design tokens and helpers for dual-theme (light & dark) animated SVG components."""

import base64
import html
import os

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

LANG_COLORS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#D97706",
    "Swift": "#F05138",
    "Python": "#3776AB",
    "Kotlin": "#7F52FF",
    "HTML": "#E34F26",
    "CSS": "#0284C7",
    "C++": "#00599C",
    "PHP": "#777BB4",
    "Vue": "#41B883",
    "Java": "#ED8B00",
}

LANG_ICON_KEYS = {
    "TypeScript": "typescript",
    "JavaScript": "javascript",
    "Swift": "swift",
    "Python": "python",
    "Kotlin": "kotlin",
    "HTML": "html5",
    "CSS": "css",
    "C++": "cplusplus",
    "PHP": "php",
    "Vue": "vuedotjs",
    "Java": "java",
}

THEMES = {
    "light": {
        "bg": "#F7F8FA",
        "surface": "#FFFFFF",
        "surface_alpha": "0.86",
        "surface_sub": "#F1F5F9",
        "border": "#E2E8F0",
        "border_strong": "#CBD5E1",
        "ink": "#0F172A",
        "ink_2": "#334155",
        "muted": "#64748B",
        "accent": "#0F172A",
        "accent_soft": "#2563EB",
        "emerald": "#059669",
        "track": "#E2E8F0",
        "spark_dim": "#94A3B8",
        "spark_hot": "#0F172A",
        "scrim_start": "#F7F8FA",
        "scrim_mid": "#F7F8FA",
        "scrim_end": "#F7F8FA",
        "scrim_op1": "0.84",
        "scrim_op2": "0.46",
        "scrim_op3": "0.02",
        "panel_overlay": "0.58",
        "card_overlay": "0.56",
        "shimmer": "#0F172A",
    },
    "dark": {
        "bg": "#0A0C10",
        "surface": "#11141C",
        "surface_alpha": "0.84",
        "surface_sub": "#161B26",
        "border": "#232836",
        "border_strong": "#32394D",
        "ink": "#F8FAFC",
        "ink_2": "#CBD5E1",
        "muted": "#94A3B8",
        "accent": "#F8FAFC",
        "accent_soft": "#38BDF8",
        "emerald": "#10B981",
        "track": "#1E2432",
        "spark_dim": "#475569",
        "spark_hot": "#E2E8F0",
        "scrim_start": "#0A0C10",
        "scrim_mid": "#0A0C10",
        "scrim_end": "#0A0C10",
        "scrim_op1": "0.84",
        "scrim_op2": "0.46",
        "scrim_op3": "0.02",
        "panel_overlay": "0.60",
        "card_overlay": "0.58",
        "shimmer": "#E2E8F0",
    },
}


def esc(text: object) -> str:
    """Escape text safely for SVG XML attributes and text nodes."""
    return html.escape(str(text), quote=True)


def img_to_data_uri(path: str) -> str:
    """Convert a local image file to a base64 data URI for self-contained SVGs."""
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    mime = "image/jpeg" if ext in {"jpg", "jpeg"} else f"image/{ext}"
    with open(path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("ascii")
    return f"data:{mime};base64,{encoded}"


def wrap_svg(width: int, height: int, css: str, body: str, defs: str = "") -> str:
    """Wrap defs, CSS keyframes, and vector markup into a standalone responsive SVG."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img">\n'
        f"  <defs>\n{defs}\n  </defs>\n"
        f"  <style>\n{css}\n  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )
