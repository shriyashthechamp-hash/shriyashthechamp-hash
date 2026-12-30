"""Fetch real GitHub profile statistics and compute deterministic contribution streaks."""

from __future__ import annotations

from typing import Any

from scripts.github.client import GitHubClient
from scripts.utils.config import USERNAME

STATS_QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC) {
      totalCount
      nodes {
        isFork
        stargazerCount
        forkCount
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def _compute_streaks(weeks: list[dict[str, Any]]) -> tuple[int, int]:
    days = [d for w in weeks for d in w.get("contributionDays", [])]
    days.sort(key=lambda d: d["date"])

    best = 0
    run = 0
    for d in days:
        if d.get("contributionCount", 0) > 0:
            run += 1
            if run > best:
                best = run
        else:
            run = 0

    # Current streak ending at today or yesterday
    current = 0
    for d in reversed(days):
        if d.get("contributionCount", 0) > 0:
            current += 1
        elif current == 0:
            # Allow today to be 0 if yesterday was active
            continue
        else:
            break
    return best, current


def fetch_statistics(client: GitHubClient, username: str = USERNAME) -> dict[str, Any]:
    data = client.graphql(STATS_QUERY, {"login": username})
    user = data["user"]
    nodes = user["repositories"]["nodes"]
    original_nodes = [n for n in nodes if not n["isFork"]]

    total_stars = sum(int(n["stargazerCount"]) for n in original_nodes)
    total_forks = sum(int(n["forkCount"]) for n in original_nodes)

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    best_streak, current_streak = _compute_streaks(cal["weeks"])

    return {
        "username": username,
        "followers": int(user["followers"]["totalCount"]),
        "public_repositories": int(user["repositories"]["totalCount"]),
        "original_repositories": len(original_nodes),
        "stars": total_stars,
        "forks": total_forks,
        "commit_contributions": int(cc["totalCommitContributions"]),
        "pull_request_contributions": int(cc["totalPullRequestContributions"]),
        "issue_contributions": int(cc["totalIssueContributions"]),
        "total_contributions_year": int(cal["totalContributions"]),
        "best_streak_days": best_streak,
        "current_streak_days": current_streak,
        "notes": {
            "scope": "Public GitHub activity over the rolling 12-month contribution window via GitHub GraphQL API.",
            "streak_method": "Longest consecutive run of days with contributionCount > 0 in contributionCalendar.",
        },
    }
