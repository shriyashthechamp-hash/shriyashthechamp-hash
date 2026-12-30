"""Aggregate real programming language byte totals across owned public repositories."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from scripts.github.client import GitHubClient
from scripts.utils.config import LANGUAGE_COLORS, USERNAME

LANG_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      nodes {
        name
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
"""


def fetch_languages(client: GitHubClient, username: str = USERNAME, top_n: int = 7) -> dict[str, Any]:
    data = client.graphql(LANG_QUERY, {"login": username})
    totals: dict[str, int] = defaultdict(int)
    colors: dict[str, str] = {}

    for repo in data["user"]["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            lang = edge["node"]["name"]
            size = int(edge["size"])
            totals[lang] += size
            if edge["node"].get("color"):
                colors[lang] = edge["node"]["color"]

    grand_total = sum(totals.values()) or 1
    ordered = sorted(totals.items(), key=lambda kv: kv[1], reverse=True)

    languages = []
    for name, byte_count in ordered[:top_n]:
        languages.append(
            {
                "name": name,
                "bytes": byte_count,
                "percentage": round(byte_count * 100.0 / grand_total, 2),
                "color": colors.get(name) or LANGUAGE_COLORS.get(name, "#58A6FF"),
            }
        )

    return {
        "username": username,
        "total_bytes": grand_total,
        "languages": languages,
    }
