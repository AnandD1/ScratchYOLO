"""Configuration settings for ScratchYOLO."""

from pathlib import Path
from typing import Tuple

# Model Configuration
MODEL_PATH = Path(__file__).parent.parent / "best.pt"
CONF_THRESHOLD = 0.25
IOU_THRESHOLD = 0.45

# Color Theme (Hex Codes)
COLORS = {
    "dark_bg": "#0E0E34",
    "medium_blue": "#252E8A",
    "purple": "#9A4D87",
    "light_blue": "#5A7FC8",
    "off_white": "#F7F6F7",
}


def hex_to_bgr(hex_color: str) -> Tuple[int, int, int]:
    """Convert hex color to BGR tuple for OpenCV.

    Args:
        hex_color: Hex color string (e.g., '#FF5733')

    Returns:
        BGR color tuple (B, G, R)
    """
    hex_color = hex_color.lstrip("#")
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return (b, g, r)
