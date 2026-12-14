"""Shared architectural design tokens and XML helpers for the unified profile canvas."""

import html

FONT_SANS = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', 'Inter', 'Segoe UI', Arial, sans-serif"
FONT_MONO = "'SF Mono', ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"

LANG_COLORS = {
    "TypeScript": "#3178C6",
    "JavaScript": "#CA8A04",
    "Swift": "#F05138",
    "Python": "#3776AB",
    "Kotlin": "#7F52FF",
    "HTML": "#E34F26",
    "CSS": "#0284C7",
    "C++": "#00599C",
    "PHP": "#6366F1",
    "Vue": "#10B981",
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
        "canvas": "#FFFFFF",
        "canvas_alt": "#FAFAFB",
        "glow_a": "#0058BC",
        "glow_b": "#6366F1",
        "hairline": "#E4E4E7",
        "hairline_strong": "#D4D4D8",
        "ink": "#111113",
        "ink_2": "#3F3F46",
        "muted": "#71717A",
        "accent": "#0058BC",
        "accent_soft": "#3B82F6",
        "emerald": "#059669",
        "track": "#ECECEF",
        "spline_dim": "#CBD5E1",
        "spline_hi": "#0058BC",
        "spline_op": "0.52",
        "bar_dim": "#CBD5E1",
        "bar_hi": "#0058BC",
    },
    "dark": {
        "canvas": "#0A0A0D",
        "canvas_alt": "#101014",
        "glow_a": "#ADC6FF",
        "glow_b": "#818CF8",
        "hairline": "#22222A",
        "hairline_strong": "#32323D",
        "ink": "#F5F5F7",
        "ink_2": "#D4D4D8",
        "muted": "#8E8E93",
        "accent": "#ADC6FF",
        "accent_soft": "#60A5FA",
        "emerald": "#34D399",
        "track": "#1C1C23",
        "spline_dim": "#3A3A48",
        "spline_hi": "#ADC6FF",
        "spline_op": "0.65",
        "bar_dim": "#2E2E38",
        "bar_hi": "#ADC6FF",
    },
}


def esc(text: object) -> str:
    """Escape text safely for SVG XML attributes and text nodes."""
    return html.escape(str(text), quote=True)


def wrap_svg(width: int, height: int, css: str, body: str, defs: str = "") -> str:
    """Wrap defs, CSS animations, and vector markup into a standalone responsive SVG."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" fill="none" role="img">\n'
        f"  <defs>\n{defs}\n  </defs>\n"
        f"  <style>\n{css}\n  </style>\n"
        f"{body}\n"
        f"</svg>\n"
    )
