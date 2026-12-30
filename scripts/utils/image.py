"""Image & pixel-art helpers for compositing and SVG embedding."""

import base64
from pathlib import Path
from PIL import Image, ImageDraw
from scripts.utils.config import Y_MATRIX_7X7


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def darken_rgb(rgb: tuple[int, int, int], factor: float = 0.72) -> tuple[int, int, int]:
    return tuple(max(0, int(c * factor)) for c in rgb)


def lighten_rgb(rgb: tuple[int, int, int], factor: float = 1.25) -> tuple[int, int, int]:
    return tuple(min(255, int(c * factor)) for c in rgb)


def draw_pixel_y(draw: ImageDraw.ImageDraw, x: int, y: int, pixel_size: int, fill: tuple[int, int, int]) -> None:
    """Draw the exact canonical 7x7 Pixel Y matrix onto a Pillow ImageDraw surface."""
    for gx, gy in Y_MATRIX_7X7:
        x0 = x + gx * pixel_size
        y0 = y + gy * pixel_size
        draw.rectangle([x0, y0, x0 + pixel_size - 1, y0 + pixel_size - 1], fill=fill)


def png_to_data_uri(path: Path) -> str:
    raw = path.read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/png;base64,{b64}"
