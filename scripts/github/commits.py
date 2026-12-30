"""Fetch and normalize real recent public commits for the animated monitor."""

from __future__ import annotations

import re
from typing import Any

from scripts.github.client import GitHubClient
from scripts.utils.config import USERNAME

# Only show commits from repositories owned by the profile user, excluding the profile repo itself
IGNORED_REPOS = {USERNAME}


def _clean_message(msg: str) -> str:
    first_line = msg.splitlines()[0].strip()
    first_line = re.sub(r"\s+", " ", first_line)
    # Strip non-ASCII chars for crisp bitmap font compatibility
    first_line = first_line.encode("ascii", "ignore").decode("ascii").strip()
    return first_line or "update repository"


def fetch_commits(client: GitHubClient, username: str = USERNAME, limit: int = 12) -> dict[str, Any]:
    commits: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()

    # 1. Recent public PushEvents
    try:
        events = client.get_json(f"users/{username}/events/public", params={"per_page": 100})
        for ev in events:
            if ev.get("type") != "PushEvent":
                continue
            repo_full = ev.get("repo", {}).get("name", "")
            owner, _, repo_short = repo_full.partition("/")
            if owner.lower() != username.lower():
                continue
            if not repo_short or repo_short.lower() in {r.lower() for r in IGNORED_REPOS}:
                continue
            created_at = ev.get("created_at", "")
            for c in ev.get("payload", {}).get("commits", []):
                sha = c.get("sha", "")[:7]
                msg = _clean_message(c.get("message", ""))
                key = (repo_short, msg)
                if key in seen:
                    continue
                seen.add(key)
                commits.append(
                    {
                        "repo": repo_short,
                        "sha": sha,
                        "message": msg,
                        "date": created_at,
                        "display": f"{repo_short}: {msg}",
                    }
                )
                if len(commits) >= limit:
                    break
            if len(commits) >= limit:
                break
    except Exception:
        pass

    # 2. Supplement from recently updated public non-fork repos so monitor always has 10-12 real commits
    if len(commits) < limit:
        repos = client.get_json(
            f"users/{username}/repos",
            params={"per_page": 20, "sort": "pushed", "type": "owner"},
        )
        for r in repos:
            if r.get("fork") or r.get("private"):
                continue
            repo_name = r["name"]
            if repo_name.lower() in {x.lower() for x in IGNORED_REPOS}:
                continue
            try:
                repo_commits = client.get_json(
                    f"repos/{username}/{repo_name}/commits",
                    params={"per_page": 3},
                )
            except Exception:
                continue
            for rc in repo_commits:
                sha = rc.get("sha", "")[:7]
                raw_msg = rc.get("commit", {}).get("message", "")
                msg = _clean_message(raw_msg)
                date = rc.get("commit", {}).get("author", {}).get("date", "")
                key = (repo_name, msg)
                if key in seen:
                    continue
                seen.add(key)
                commits.append(
                    {
                        "repo": repo_name,
                        "sha": sha,
                        "message": msg,
                        "date": date,
                        "display": f"{repo_name}: {msg}",
                    }
                )
                if len(commits) >= limit:
                    break
            if len(commits) >= limit:
                break

    return {
        "username": username,
        "count": len(commits),
        "commits": commits[:limit],
    }
