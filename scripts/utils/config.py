"""Central configuration and design tokens derived from DESIGN.md."""

from pathlib import Path

USERNAME = "shriyashthechamp-hash"
DISPLAY_NAME = "Shriyash Deshmukh"
PLACARD_TEXT = "SHRIYASHTHECHAMP"
TAGLINE = "Product-Focused Full-Stack & AI/ML Engineer"
EDUCATION = "B.Tech CS (AI/ML) '29 · Newton School of Technology, Pune"

REPO_ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = REPO_ROOT / "assets"
PIXEL_ART_DIR = ASSETS_DIR / "pixel-art"
FONTS_DIR = ASSETS_DIR / "fonts"
MOTIFS_DIR = ASSETS_DIR / "motifs"
GENERATED_DIR = ASSETS_DIR / "generated"
CARDS_DIR = GENERATED_DIR / "cards"
DATA_DIR = REPO_ROOT / "data"

ROOM_BASE_PATH = PIXEL_ART_DIR / "room-base.png"
ZONES_PATH = PIXEL_ART_DIR / "compositing-zones.json"
AVATAR_116_PATH = PIXEL_ART_DIR / "avatar-116.png"
PROJECTS_MANIFEST_PATH = DATA_DIR / "projects.json"

# Canonical 7x7 Pixel Y matrix from DESIGN.md Section 9
Y_MATRIX_7X7 = [
    (0, 0), (6, 0),
    (0, 1), (1, 1), (5, 1), (6, 1),
    (1, 2), (2, 2), (4, 2), (5, 2),
    (2, 3), (3, 3), (4, 3),
    (3, 4),
    (3, 5),
    (3, 6),
]

# Design tokens from DESIGN.md Section 4
THEMES = {
    "dark": {
        "canvas": "#0E1117",
        "surface": "#161B22",
        "border": "#272C35",
        "green": "#64B75D",
        "text_primary": "#FFFFFF",
        "text_secondary": "#D0D7DE",
        "text_muted": "#9298A0",
        "avatar_outer": "#FFFFFF",
        "avatar_inner": "#161B22",
        "thumb_border": "#2B323C",
    },
    "light": {
        "canvas": "#FFFFFF",
        "surface": "#F6F8FA",
        "border": "#D0D7DE",
        "green": "#1A7F37",
        "text_primary": "#1F2328",
        "text_secondary": "#24292F",
        "text_muted": "#57606A",
        "avatar_outer": "#1F2328",
        "avatar_inner": "#FFFFFF",
        "thumb_border": "#D0D7DE",
    },
}

# GitHub Linguist colors for bookshelf & project cards
LANGUAGE_COLORS = {
    "TypeScript": "#3178C6",
    "Python": "#3572A5",
    "JavaScript": "#F1E05A",
    "CSS": "#663399",
    "HTML": "#E34C26",
    "Jupyter Notebook": "#DA5B0B",
    "Shell": "#89E051",
    "Astro": "#FF5A03",
    "Dockerfile": "#384D54",
    "SQL": "#E38C00",
}
