"""Milestone 2: Animated pixel-art hero compositor (hero.gif + hero-preview.png)."""

from __future__ import annotations

import json
import sys
from PIL import Image, ImageDraw

from scripts.generators.bookshelf import draw_bookshelf
from scripts.generators.monitor import build_monitor_frames
from scripts.utils.config import (
    DATA_DIR,
    GENERATED_DIR,
    PLACARD_TEXT,
    ROOM_BASE_PATH,
    ZONES_PATH,
)
from scripts.utils.fonts import load_font
from scripts.utils.image import draw_pixel_y

# Crisp 5x5 pixel 'Z' bitmap for sleeping cat animation
_Z_PIXELS = [
    (0, 0), (1, 0), (2, 0), (3, 0), (4, 0),
    (3, 1),
    (2, 2),
    (1, 3),
    (0, 4), (1, 4), (2, 4), (3, 4), (4, 4),
]


def _draw_placard_text(img: Image.Image, zones: dict) -> None:
    """Center SHRIYASHTHECHAMP inside the measured blank cream placard."""
    plac = zones["name_placard"]
    draw = ImageDraw.Draw(img)
    # Choose largest pixel font size that fits cleanly with horizontal padding
    font = load_font("PressStart2P-Regular.ttf", 18)
    for sz in (20, 19, 18, 17, 16):
        candidate = load_font("PressStart2P-Regular.ttf", sz)
        bbox = draw.textbbox((0, 0), PLACARD_TEXT, font=candidate)
        tw = bbox[2] - bbox[0]
        if tw <= plac["width"] - 28:
            font = candidate
            break

    bbox = draw.textbbox((0, 0), PLACARD_TEXT, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = plac["x"] + (plac["width"] - tw) // 2 - bbox[0]
    ty = plac["y"] + (plac["height"] - th) // 2 - bbox[1]

    # Subtle 2px warm drop shadow + crisp dark ink text
    draw.text((tx + 2, ty + 2), PLACARD_TEXT, font=font, fill=(212, 192, 165))
    draw.text((tx, ty), PLACARD_TEXT, font=font, fill=(32, 24, 20))


def _draw_mug_monogram(img: Image.Image, zones: dict) -> None:
    """Stamp the canonical 7x7 pixel Y onto the cream coffee mug."""
    mug = zones["coffee_mug"]
    draw = ImageDraw.Draw(img)
    # Mug body occupies the left ~32px (handle is on the right ~12px)
    pixel_size = 2
    y_size = 7 * pixel_size  # 14x14 px
    body_w = mug["width"] - 10
    mx = mug["x"] + (body_w - y_size) // 2
    my = mug["y"] + (mug["height"] - y_size) // 2 + 1
    draw_pixel_y(draw, mx, my, pixel_size=pixel_size, fill=(100, 183, 93))


def _draw_cat_z(frame: Image.Image, zones: dict, frame_idx: int, num_frames: int) -> None:
    """Draw a subtle floating pixel 'Z' rising above the sleeping cat and fading smoothly."""
    cat = zones["sleeping_cat"]
    draw = ImageDraw.Draw(frame)

    # 30-frame cycle repeated twice across 60 frames
    phase = (frame_idx % 30) / 30.0
    if phase > 0.82:
        return  # brief calm pause before next Z appears

    t = phase / 0.82  # 0.0 -> 1.0
    base_x = cat["x"] + 28 + int(6 * t)
    base_y = cat["y"] - 10 - int(26 * t)

    # 3-step terminal-muted fade so it blends gently into the dark navy wall
    if t < 0.25:
        color = (118, 130, 152)
        px = 2
    elif t < 0.65:
        color = (152, 166, 188)
        px = 2
    else:
        color = (72, 82, 104)
        px = 2

    for gx, gy in _Z_PIXELS:
        x0 = base_x + gx * px
        y0 = base_y + gy * px
        draw.rectangle([x0, y0, x0 + px - 1, y0 + px - 1], fill=color)


def generate_hero() -> dict[str, str | int]:
    zones = json.loads(ZONES_PATH.read_text(encoding="utf-8"))
    commits_data = json.loads((DATA_DIR / "commits.json").read_text(encoding="utf-8"))
    languages_data = json.loads((DATA_DIR / "languages.json").read_text(encoding="utf-8"))

    # Start from untouched 960x496 master room base
    base = Image.open(ROOM_BASE_PATH).convert("RGB")
    _draw_placard_text(base, zones)
    draw_bookshelf(ImageDraw.Draw(base), languages_data, zones)
    _draw_mug_monogram(base, zones)

    num_frames = 60
    mon = zones["monitor_screen"]
    monitor_frames = build_monitor_frames(commits_data, zones, num_frames=num_frames)

    # Build a shared 96-color palette with exact luminous terminal colors pinned
    # so GIF quantization never dulls or shifts the terminal text colors.
    first_full = base.copy()
    first_full.paste(monitor_frames[0], (mon["x"], mon["y"]))
    _draw_cat_z(first_full, zones, 10, num_frames)
    base_q = first_full.quantize(colors=88, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pinned_rgb = [
        (9, 27, 54),      # #091B36 monitor screen bg
        (100, 217, 138),  # #64D98A primary commit text
        (126, 221, 160),  # #7EDDA0 highlighted repo names
        (232, 240, 232),  # #E8F0E8 terminal command/header
        (100, 255, 139),  # #64FF8B luminous cursor
        (34, 74, 122),    # divider under prompt
        (152, 166, 188),  # cat Z bright
        (118, 130, 152),  # cat Z mid
    ]
    pal = list(base_q.getpalette()[: 88 * 3])
    for rgb in pinned_rgb:
        pal.extend(rgb)
    pal.extend([0] * (768 - len(pal)))
    palette_ref = Image.new("P", (1, 1))
    palette_ref.putpalette(pal)

    quantized_frames: list[Image.Image] = []
    preview_frame: Image.Image | None = None

    for idx in range(num_frames):
        frame = base.copy()
        frame.paste(monitor_frames[idx], (mon["x"], mon["y"]))
        _draw_cat_z(frame, zones, idx, num_frames)
        if idx == 10:
            preview_frame = frame.copy()
        q = frame.quantize(palette=palette_ref, dither=Image.Dither.NONE)
        quantized_frames.append(q)

    GENERATED_DIR.mkdir(parents=True, exist_ok=True)
    preview_path = GENERATED_DIR / "hero-preview.png"
    gif_path = GENERATED_DIR / "hero.gif"

    assert preview_frame is not None
    preview_frame.save(preview_path, format="PNG", optimize=True)
    quantized_frames[0].save(
        gif_path,
        format="GIF",
        save_all=True,
        append_images=quantized_frames[1:],
        duration=110,
        loop=0,
        optimize=True,
    )

    return {
        "preview": str(preview_path),
        "gif": str(gif_path),
        "gif_bytes": gif_path.stat().st_size,
        "preview_bytes": preview_path.stat().st_size,
        "frames": num_frames,
    }


if __name__ == "__main__":
    res = generate_hero()
    print(
        f"Generated hero: {res['gif']} ({res['gif_bytes'] / 1024:.1f} KB, {res['frames']} frames) "
        f"& preview ({res['preview_bytes'] / 1024:.1f} KB)"
    )
    sys.exit(0)
