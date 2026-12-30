"""Milestone 3: Retro-terminal dashboard SVG generators (About, Stats, Headings, Y Dividers & Footer)."""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

from scripts.utils.config import (
    AVATAR_116_PATH,
    DATA_DIR,
    DISPLAY_NAME,
    EDUCATION,
    GENERATED_DIR,
    MOTIFS_DIR,
    TAGLINE,
    THEMES,
    USERNAME,
    Y_MATRIX_7X7,
)
from scripts.utils.fonts import pixel_text_width, render_pixel_text_svg
from scripts.utils.image import png_to_data_uri

SECTIONS = [
    ("projects", "PROJECTS"),
    ("tech-stack", "TECH STACK"),
    ("activity", "ACTIVITY"),
    ("open-source", "OPEN SOURCE"),
    ("achievements", "ACHIEVEMENTS"),
    ("connect", "CONNECT"),
]

# Crisp 5x5 pixel star for About & Project cards
_STAR_5X5 = [
    (2, 0),
    (2, 1),
    (0, 2), (1, 2), (2, 2), (3, 2), (4, 2),
    (1, 3), (2, 3), (3, 3),
    (1, 4), (3, 4),
]


def render_pixel_star(x: int, y: int, scale: int, fill: str) -> str:
    rects = "".join(
        f'<rect x="{x + gx * scale}" y="{y + gy * scale}" width="{scale}" height="{scale}" />'
        for gx, gy in _STAR_5X5
    )
    return f'<g fill="{fill}" shape-rendering="crispEdges">{rects}</g>'


def render_pixel_y_svg(x: int, y: int, scale: int, fill: str, cls: str = "") -> str:
    cls_attr = f' class="{cls}"' if cls else ""
    rects = "".join(
        f'<rect x="{x + gx * scale}" y="{y + gy * scale}" width="{scale}" height="{scale}" />'
        for gx, gy in Y_MATRIX_7X7
    )
    return f'<g fill="{fill}" shape-rendering="crispEdges"{cls_attr}>{rects}</g>'


def _generate_about(stats: dict, theme_name: str, avatar_uri: str) -> str:
    t = THEMES[theme_name]
    w, h = 960, 178
    kicker = render_pixel_text_svg("> ABOUT", x=30, y=28, scale=2, fill=t["green"])

    followers = stats.get("followers", 0)
    repos = stats.get("original_repositories", stats.get("public_repositories", 0))
    stars = stats.get("stars", 0)
    meta_text = f"{followers} followers  ·  {repos} repositories  ·  {stars} stars"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="About {html.escape(DISPLAY_NAME)} (@{html.escape(USERNAME)})">
  <defs>
    <clipPath id="av-clip-{theme_name}">
      <rect x="808" y="31" width="116" height="116" rx="4" />
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
  {kicker}
  <text x="30" y="78" fill="{t['text_primary']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif" font-size="25" font-weight="700" letter-spacing="-0.4">{html.escape(DISPLAY_NAME)} <tspan fill="{t['text_muted']}" font-size="16" font-weight="500">@{html.escape(USERNAME)}</tspan></text>
  <text x="30" y="108" fill="{t['text_secondary']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif" font-size="14.5">{html.escape(TAGLINE)}</text>
  <text x="30" y="130" fill="{t['text_muted']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif" font-size="13">{html.escape(EDUCATION)}</text>
  <text x="30" y="156" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="12">{html.escape(meta_text)}</text>

  <!-- Double-framed pixel-art portrait (ref2.png style) -->
  <rect x="800" y="23" width="132" height="132" rx="6" fill="{t['avatar_outer']}" />
  <rect x="804" y="27" width="124" height="124" rx="5" fill="{t['avatar_inner']}" />
  <image href="{avatar_uri}" x="808" y="31" width="116" height="116" clip-path="url(#av-clip-{theme_name})" style="image-rendering:pixelated" />
</svg>
"""


def _generate_stats(stats: dict, theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 960, 108

    items = [
        (str(stats.get("commit_contributions", 0)), "COMMITS"),
        (str(stats.get("pull_request_contributions", 0)), "PULL REQS"),
        (str(stats.get("stars", 0)), "STARS"),
        (f"{stats.get('best_streak_days', 0)}D", "BEST STREAK"),
    ]

    cols = []
    col_w = 232
    start_x = 32
    for idx, (val, label) in enumerate(items):
        cx = start_x + idx * col_w
        num_svg = render_pixel_text_svg(val, x=cx, y=24, scale=4, fill=t["text_primary"])
        lbl_svg = render_pixel_text_svg(label, x=cx, y=68, scale=2, fill=t["text_muted"])
        cols.append(f"  {num_svg}\n  {lbl_svg}")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="GitHub Statistics: {items[0][0]} commits, {items[1][0]} pull requests, {items[2][0]} stars, {items[3][0]} best streak">
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
{chr(10).join(cols)}
</svg>
"""


def _generate_heading(title: str, theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 960, 32
    prompt = f"> {title}"
    scale = 2
    txt_svg = render_pixel_text_svg(prompt, x=2, y=9, scale=scale, fill=t["green"])
    line_x0 = 2 + pixel_text_width(prompt, scale=scale) + 18
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(title)}">
  {txt_svg}
  <line x1="{line_x0}" y1="16" x2="{w - 2}" y2="16" stroke="{t['border']}" stroke-width="1.5" stroke-dasharray="5 6" />
</svg>
"""


def _generate_y_divider(theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 960, 26
    y_svg = render_pixel_y_svg(x=473, y=6, scale=2, fill=t["green"], cls="y-pulse")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="presentation" aria-hidden="true">
  <style>
    .y-pulse {{ animation: yp 3.4s ease-in-out infinite; }}
    @keyframes yp {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.45; }} }}
    @media (prefers-reduced-motion: reduce) {{ .y-pulse {{ animation: none; }} }}
  </style>
  <line x1="2" y1="13" x2="454" y2="13" stroke="{t['border']}" stroke-width="1.5" stroke-dasharray="5 6" />
  {y_svg}
  <line x1="506" y1="13" x2="{w - 2}" y2="13" stroke="{t['border']}" stroke-width="1.5" stroke-dasharray="5 6" />
</svg>
"""


def _generate_footer(theme_name: str) -> str:
    t = THEMES[theme_name]
    w, h = 960, 68
    y_svg = render_pixel_y_svg(x=28, y=23, scale=3, fill=t["green"], cls="y-pulse")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Shriyash Deshmukh — Pune, India — Pixel-art GitHub Profile">
  <style>
    .y-pulse {{ animation: yp 3.2s ease-in-out infinite; }}
    @keyframes yp {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.45; }} }}
    @media (prefers-reduced-motion: reduce) {{ .y-pulse {{ animation: none; }} }}
  </style>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
  {y_svg}
  <text x="64" y="38" fill="{t['text_primary']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="12.5" font-weight="600" letter-spacing="1.2">SHRIYASH DESHMUKH  ·  PUNE, INDIA</text>
  <text x="{w - 28}" y="38" text-anchor="end" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="11.5" letter-spacing="1.0">AUTOMATED PIXEL-ART PROFILE  ·  LIVE GITHUB DATA</text>
</svg>
"""


def generate_dashboard() -> list[str]:
    stats = json.loads((DATA_DIR / "statistics.json").read_text(encoding="utf-8"))
    avatar_uri = png_to_data_uri(AVATAR_116_PATH)

    headings_dir = GENERATED_DIR / "headings"
    headings_dir.mkdir(parents=True, exist_ok=True)
    MOTIFS_DIR.mkdir(parents=True, exist_ok=True)

    written: list[str] = []
    for theme in ("dark", "light"):
        about_p = GENERATED_DIR / f"about-{theme}.svg"
        about_p.write_text(_generate_about(stats, theme, avatar_uri), encoding="utf-8")
        written.append(str(about_p))

        stats_p = GENERATED_DIR / f"stats-{theme}.svg"
        stats_p.write_text(_generate_stats(stats, theme), encoding="utf-8")
        written.append(str(stats_p))

        for slug, label in SECTIONS:
            hp = headings_dir / f"{slug}-{theme}.svg"
            hp.write_text(_generate_heading(label, theme), encoding="utf-8")
            written.append(str(hp))

        dp = MOTIFS_DIR / f"y-divider-{theme}.svg"
        dp.write_text(_generate_y_divider(theme), encoding="utf-8")
        written.append(str(dp))

        fp = MOTIFS_DIR / f"footer-{theme}.svg"
        fp.write_text(_generate_footer(theme), encoding="utf-8")
        written.append(str(fp))

    return written


if __name__ == "__main__":
    files = generate_dashboard()
    print(f"Generated {len(files)} dashboard, heading, and motif SVGs.")
    sys.exit(0)
