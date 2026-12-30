"""Dynamic pixel-art language bookshelf renderer driven by data/languages.json."""

from __future__ import annotations

from typing import Any
from PIL import ImageDraw

from scripts.utils.image import darken_rgb, hex_to_rgb, lighten_rgb


def draw_bookshelf(draw: ImageDraw.ImageDraw, languages_data: dict[str, Any], zones: dict[str, Any]) -> None:
    """Render pixel-art language books resting on the measured upper shelf."""
    langs = languages_data.get("languages", [])[:6]
    if not langs:
        return

    shelf = zones["upper_shelf"]
    shelf_x0 = shelf["x"] + 12
    shelf_max_x = shelf["x"] + shelf["width"] - 12
    shelf_top_y = shelf["y"]

    # Deterministic varied heights (px) so the shelf looks handcrafted, not uniform bars
    height_cycle = [50, 44, 48, 40, 46, 38]
    outline = (17, 21, 24)  # #111518 pixel outline

    cursor_x = shelf_x0
    for idx, lang in enumerate(langs):
        pct = float(lang.get("percentage", 1.0))
        # Width gently reflects language share while staying crisp and balanced (18..34 px)
        if pct >= 40:
            bw = 34
        elif pct >= 20:
            bw = 28
        elif pct >= 4:
            bw = 22
        else:
            bw = 18

        if cursor_x + bw > shelf_max_x:
            break

        bh = height_cycle[idx % len(height_cycle)]
        y0 = shelf_top_y - bh
        y1 = shelf_top_y - 1
        x0 = cursor_x
        x1 = cursor_x + bw - 1

        base_rgb = hex_to_rgb(lang.get("color", "#58A6FF"))
        hi_rgb = lighten_rgb(base_rgb, 1.22)
        sh_rgb = darken_rgb(base_rgb, 0.72)

        # Outer 2px dark pixel frame
        draw.rectangle([x0, y0, x1, y1], fill=outline)
        # Main spine fill
        draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y1 - 2], fill=base_rgb)
        # Top edge highlight & right side shadow
        draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + 3], fill=hi_rgb)
        draw.rectangle([x1 - 5, y0 + 2, x1 - 2, y1 - 2], fill=sh_rgb)
        # Small horizontal spine markings (book bands)
        band_y1 = y0 + 8
        band_y2 = y1 - 9
        draw.rectangle([x0 + 4, band_y1, x1 - 6, band_y1 + 1], fill=hi_rgb)
        draw.rectangle([x0 + 4, band_y2, x1 - 6, band_y2 + 1], fill=sh_rgb)

        cursor_x += bw + 4
