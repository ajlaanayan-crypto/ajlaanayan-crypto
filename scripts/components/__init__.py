"""SVG component exports for the unified GitHub profile."""

from .icons import render_icon
from .monolith import render_profile_monolith
from .svg_utils import esc

__all__ = ["esc", "render_icon", "render_profile_monolith"]
