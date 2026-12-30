"""Milestone 3: Generate exactly 5 retro-terminal pixel-art project card SVGs (dark & light)."""

from __future__ import annotations

import html
import json
import sys
import textwrap

from scripts.generators.dashboard import render_pixel_star
from scripts.utils.config import CARDS_DIR, DATA_DIR, LANGUAGE_COLORS, REPO_ROOT, THEMES
from scripts.utils.fonts import render_pixel_text_svg
from scripts.utils.image import png_to_data_uri


def _wrap_two_lines(text: str, width: int = 44) -> list[str]:
    lines = textwrap.wrap(text.strip(), width=width)
    if len(lines) <= 2:
        return lines
    second = lines[1]
    if len(second) > width - 3:
        second = second[: width - 3].rstrip()
    return [lines[0], second + "..."]


def _render_card(project: dict, theme_name: str, sprite_uri: str) -> str:
    t = THEMES[theme_name]
    w, h = 472, 140
    title = html.escape(project["title"])
    desc_lines = _wrap_two_lines(project["description"], width=52)
    stars = str(project.get("stars", 0))
    lang = project.get("language", "TypeScript")
    lang_color = LANGUAGE_COLORS.get(lang, "#58A6FF")

    star_icon = render_pixel_star(x=136, y=108, scale=2, fill=t["green"])
    star_num = render_pixel_text_svg(stars, x=152, y=106, scale=2, fill=t["green"])

    desc_svg = ""
    for idx, line in enumerate(desc_lines):
        dy = 64 + idx * 17
        desc_svg += (
            f'  <text x="136" y="{dy}" fill="{t["text_muted"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Inter, Helvetica, Arial, sans-serif" '
            f'font-size="12.5">{html.escape(line)}</text>\n'
        )

    clip_id = f"sp-{project['id']}-{theme_name}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title} — {html.escape(lang)} project card">
  <defs>
    <clipPath id="{clip_id}">
      <rect x="20" y="22" width="96" height="96" rx="8" />
    </clipPath>
  </defs>
  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1" />
  <rect x="19.5" y="21.5" width="97" height="97" rx="8.5" fill="none" stroke="{t['thumb_border']}" stroke-width="1" />
  <image href="{sprite_uri}" x="20" y="22" width="96" height="96" clip-path="url(#{clip_id})" style="image-rendering:pixelated" />

  <text x="136" y="42" fill="{t['text_primary']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif" font-size="16" font-weight="700" letter-spacing="-0.2">{title}</text>
{desc_svg}  {star_icon}
  {star_num}

  <circle cx="358" cy="113" r="4.5" fill="{lang_color}" />
  <text x="369" y="117" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace" font-size="12">{html.escape(lang)}</text>
</svg>
"""


def generate_project_cards() -> list[str]:
    repos_data = json.loads((DATA_DIR / "repositories.json").read_text(encoding="utf-8"))
    featured = repos_data.get("featured", [])
    if len(featured) != 5:
        raise ValueError(f"Expected exactly 5 featured projects, found {len(featured)}")

    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    written: list[str] = []

    for proj in featured:
        sprite_path = REPO_ROOT / proj["sprite"]
        if not sprite_path.exists():
            raise FileNotFoundError(f"Missing project sprite: {sprite_path}")
        sprite_uri = png_to_data_uri(sprite_path)
        for theme in ("dark", "light"):
            out = CARDS_DIR / f"{proj['id']}-{theme}.svg"
            out.write_text(_render_card(proj, theme, sprite_uri), encoding="utf-8")
            written.append(str(out))

    return written


if __name__ == "__main__":
    files = generate_project_cards()
    print(f"Generated {len(files)} project card SVGs (5 projects x 2 themes).")
    sys.exit(0)
