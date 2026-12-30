"""Authenticated GitHub REST + GraphQL client with retry and rate-limit awareness."""

from __future__ import annotations

import os
import subprocess
import time
from typing import Any

import requests

REST_BASE = "https://api.github.com"
GRAPHQL_URL = "https://api.github.com/graphql"


def _resolve_token() -> str | None:
    """Resolve token from env (GitHub Actions) or local `gh auth token` CLI."""
    for key in ("PROFILE_TOKEN", "GITHUB_TOKEN", "GH_TOKEN"):
        val = os.environ.get(key)
        if val:
            return val.strip()
    try:
        res = subprocess.run(
            ["gh", "auth", "token"],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        if res.returncode == 0 and res.stdout.strip():
            return res.stdout.strip()
    except OSError:
        pass
    return None


class GitHubClient:
    def __init__(self, timeout: int = 20, max_retries: int = 3) -> None:
        self.timeout = timeout
        self.max_retries = max_retries
        self.session = requests.Session()
        self.token = _resolve_token()
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "shriyashthechamp-hash-profile-builder",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        self.session.headers.update(headers)

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> Any:
        url = path if path.startswith("http") else f"{REST_BASE}/{path.lstrip('/')}"
        last_err: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                resp = self.session.get(url, params=params, timeout=self.timeout)
                if resp.status_code in (429, 500, 502, 503, 504):
                    wait = min(2 ** attempt, 10)
                    time.sleep(wait)
                    continue
                if resp.status_code == 403 and resp.headers.get("X-RateLimit-Remaining") == "0":
                    raise RuntimeError("GitHub REST API rate limit exceeded")
                resp.raise_for_status()
                return resp.json()
            except Exception as exc:
                last_err = exc
                if attempt < self.max_retries:
                    time.sleep(1.5 * attempt)
        raise RuntimeError(f"GET {url} failed after {self.max_retries} attempts: {last_err}")

    def graphql(self, query: str, variables: dict[str, Any] | None = None) -> dict[str, Any]:
        if not self.token:
            raise RuntimeError("GraphQL API requires an authenticated GitHub token")
        payload = {"query": query, "variables": variables or {}}
        last_err: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                resp = self.session.post(GRAPHQL_URL, json=payload, timeout=self.timeout)
                if resp.status_code in (429, 500, 502, 503, 504):
                    time.sleep(min(2 ** attempt, 10))
                    continue
                resp.raise_for_status()
                body = resp.json()
                if "errors" in body and body["errors"]:
                    raise RuntimeError(f"GraphQL errors: {body['errors']}")
                return body["data"]
            except Exception as exc:
                last_err = exc
                if attempt < self.max_retries:
                    time.sleep(1.5 * attempt)
        raise RuntimeError(f"GraphQL request failed: {last_err}")
