"""Milestone 1 entry point: fetch real GitHub data and write structured JSON files."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from scripts.github.client import GitHubClient
from scripts.github.commits import fetch_commits
from scripts.github.languages import fetch_languages
from scripts.github.repositories import fetch_repositories
from scripts.github.statistics import fetch_statistics
from scripts.utils.config import DATA_DIR, USERNAME


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload["fetched_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    client = GitHubClient()
    repos = fetch_repositories(client, USERNAME)
    commits = fetch_commits(client, USERNAME, limit=12)
    stats = fetch_statistics(client, USERNAME)
    langs = fetch_languages(client, USERNAME, top_n=7)

    _write_json(DATA_DIR / "repositories.json", repos)
    _write_json(DATA_DIR / "commits.json", commits)
    _write_json(DATA_DIR / "statistics.json", stats)
    _write_json(DATA_DIR / "languages.json", langs)

    print(
        f"Fetched live GitHub data for {USERNAME}: "
        f"{repos['featured_count']} featured repos, "
        f"{commits['count']} commits, "
        f"{stats['commit_contributions']} commit contributions, "
        f"{stats['pull_request_contributions']} PRs, "
        f"{stats['stars']} stars, "
        f"{stats['best_streak_days']}D best streak, "
        f"{len(langs['languages'])} languages."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
