"""Shared helpers for generating lightweight, GitHub-safe animated SVG components."""

import base64
import html
import os

FONT_SANS = "ui-sans-serif, -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

LANG_COLORS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#F7DF1E",
    "Swift": "#F05138",
    "Python": "#3776AB",
    "Kotlin": "#A97BFF",
    "HTML": "#E34F26",
    "CSS": "#38BDF8",
    "C++": "#00599C",
    "PHP": "#777BB4",
    "Vue": "#41B883",
    "Java": "#ED8B00",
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
