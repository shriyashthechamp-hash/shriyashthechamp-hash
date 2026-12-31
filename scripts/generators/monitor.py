"""Retro terminal commit-scrolling frame renderer for the hero monitor."""

from __future__ import annotations

from typing import Any
from PIL import Image, ImageDraw

from scripts.utils.fonts import load_font
from scripts.utils.image import hex_to_rgb


def _truncate_line(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[: max_chars - 1].rstrip() + "~"


def build_monitor_frames(
    commits_data: dict[str, Any],
    zones: dict[str, Any],
    num_frames: int = 60,
) -> list[Image.Image]:
    """Render seamless scrolling `$ git log --oneline` terminal frames sized to monitor_screen."""
    mon = zones["monitor_screen"]
    mw, mh = mon["width"], mon["height"]
    bg_rgb = hex_to_rgb(zones.get("monitor_fill_hex", "#091B36"))

    font_header = load_font("JetBrainsMono-Regular.ttf", 11)
    font_line = load_font("JetBrainsMono-Regular.ttf", 10)

    raw_commits = commits_data.get("commits", [])
    if not raw_commits:
        lines = [("SYSTEM", "Waiting for public commit activity...")]
    else:
        lines = []
        for c in raw_commits[:10]:
            repo = c.get("repo", "repo")
            msg = c.get("message", "update")
            lines.append((repo, msg))

    # Layout constants inside the 324x155 monitor viewport
    pad_x = 9
    header_h = 22
    body_h = mh - header_h - 4
    line_h = 16
    max_chars = 40

    # Build seamless double-stacked commit strip so modulo scroll loops cleanly
    single_h = max(len(lines) * line_h, body_h)
    strip = Image.new("RGB", (mw, single_h * 2), bg_rgb)
    sdraw = ImageDraw.Draw(strip)
    # 1-bit crisp bitmap mode eliminates dark anti-alias dimming on small terminal text
    sdraw.fontmode = "1"

    repo_color = (126, 221, 160)   # #7EDDA0 highlighted repository names
    msg_color = (100, 217, 138)    # #64D98A vivid primary commit text
    header_color = (232, 240, 232) # #E8F0E8 bright terminal command header
    cursor_color = (100, 255, 139) # #64FF8B luminous terminal cursor

    for copy_idx in range(2):
        base_y = copy_idx * single_h
        for i, (repo, msg) in enumerate(lines):
            y = base_y + i * line_h + 2
            prefix = f"{repo}: "
            full = _truncate_line(prefix + msg, max_chars)
            shown_prefix = full[: len(prefix)]
            shown_msg = full[len(prefix) :]
            sdraw.text((pad_x, y), shown_prefix, font=font_line, fill=repo_color)
            pw = sdraw.textlength(shown_prefix, font=font_line)
            if shown_msg:
                sdraw.text((pad_x + int(pw), y), shown_msg, font=font_line, fill=msg_color)

    frames: list[Image.Image] = []
    prompt_text = "$ git log --oneline"

    for f_idx in range(num_frames):
        frame = Image.new("RGB", (mw, mh), bg_rgb)
        fdraw = ImageDraw.Draw(frame)
        fdraw.fontmode = "1"

        # Scroll offset wraps cleanly over single_h
        offset_y = int((f_idx * single_h) / num_frames)
        crop = strip.crop((0, offset_y, mw, offset_y + body_h))
        frame.paste(crop, (0, header_h + 2))

        # Pinned terminal header bar
        fdraw.rectangle([0, 0, mw - 1, header_h], fill=bg_rgb)
        fdraw.text((pad_x, 6), prompt_text, font=font_header, fill=header_color)
        # Subtle blinking block cursor (toggles calmly every 6 frames)
        if (f_idx // 6) % 2 == 0:
            cx = pad_x + int(fdraw.textlength(prompt_text, font=font_header)) + 5
            fdraw.rectangle([cx, 7, cx + 6, 17], fill=cursor_color)
        # Hairline divider under prompt
        fdraw.line([(pad_x, header_h - 1), (mw - pad_x, header_h - 1)], fill=(34, 74, 122), width=1)

        # Clean bottom margin mask so lines clip cleanly inside the monitor bezel
        fdraw.rectangle([0, mh - 4, mw - 1, mh - 1], fill=bg_rgb)
        frames.append(frame)

    return frames
