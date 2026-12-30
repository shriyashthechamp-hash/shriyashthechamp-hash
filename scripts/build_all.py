"""Master generator entry point: builds hero GIF, dashboard SVGs, and 5 project cards."""

from __future__ import annotations

import sys

from scripts.generators.dashboard import generate_dashboard
from scripts.generators.hero import generate_hero
from scripts.generators.project_cards import generate_project_cards


def main() -> int:
    hero = generate_hero()
    dash = generate_dashboard()
    cards = generate_project_cards()
    print(
        f"Build complete: hero.gif ({hero['gif_bytes'] / 1024:.1f} KB), "
        f"{len(dash)} dashboard/motif SVGs, {len(cards)} project card SVGs."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
