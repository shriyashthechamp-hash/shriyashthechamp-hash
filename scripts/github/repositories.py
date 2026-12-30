"""Fetch public repositories and hydrate the 5 featured project definitions."""

from __future__ import annotations

import json
from typing import Any

from scripts.github.client import GitHubClient
from scripts.utils.config import PROJECTS_MANIFEST_PATH, USERNAME


def fetch_repositories(client: GitHubClient, username: str = USERNAME) -> dict[str, Any]:
    raw_repos = client.get_json(
        f"users/{username}/repos",
        params={"per_page": 100, "sort": "updated", "type": "owner"},
    )
    by_name = {r["name"]: r for r in raw_repos if not r.get("private", False)}

    manifest = json.loads(PROJECTS_MANIFEST_PATH.read_text(encoding="utf-8"))
    featured = []
    for item in manifest:
        repo_name = item["repo"]
        meta = by_name.get(repo_name)
        if meta is None:
            meta = client.get_json(f"repos/{username}/{repo_name}")
        featured.append(
            {
                "id": item["id"],
                "repo": repo_name,
                "title": item["title"],
                "description": item["description"],
                "github_description": meta.get("description") or "",
                "url": meta["html_url"],
                "homepage": meta.get("homepage") or "",
                "language": meta.get("language") or "TypeScript",
                "stars": int(meta.get("stargazers_count", 0)),
                "forks": int(meta.get("forks_count", 0)),
                "updated_at": meta.get("updated_at", ""),
                "sprite": item["sprite"],
                "accent": item["accent"],
            }
        )

    non_fork_public = [r for r in raw_repos if not r.get("fork") and not r.get("private")]
    return {
        "username": username,
        "public_repo_count": len(raw_repos),
        "original_repo_count": len(non_fork_public),
        "featured_count": len(featured),
        "featured": featured,
    }
