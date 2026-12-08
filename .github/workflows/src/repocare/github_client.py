import os
import re
from urllib.parse import quote

import requests

API_ROOT = "https://api.github.com"
PART = re.compile(r"^[A-Za-z0-9_.-]+$")


def parse_repo(value: str) -> tuple[str, str]:
    value = value.strip().rstrip("/")
    value = re.sub(r"^https?://github\.com/", "", value, flags=re.IGNORECASE)
    value = value.removesuffix(".git")
    parts = value.split("/")
    if (
        len(parts) != 2
        or any(not p or p in {".", ".."} or not PART.fullmatch(p) for p in parts)
    ):
        raise ValueError("Use owner/repository or a GitHub repository URL.")
    return parts[0], parts[1]


class GitHubClient:
    def __init__(self, token: str | None = None, timeout: int = 15):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        })
        token = token or os.getenv("GITHUB_TOKEN")
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"

    def _get(self, endpoint: str):
        response = self.session.get(f"{API_ROOT}{endpoint}", timeout=self.timeout)
        if response.status_code == 404:
            raise ValueError("Repository not found or not public.")
        response.raise_for_status()
        return response.json()

    def repository(self, owner: str, repo: str) -> dict:
        return self._get(f"/repos/{quote(owner)}/{quote(repo)}")

    def issues(self, owner: str, repo: str, limit: int = 10) -> list[dict]:
        limit = max(1, min(int(limit), 100))
        data = self._get(
            f"/repos/{quote(owner)}/{quote(repo)}/issues?state=open&per_page={limit}"
        )
        return [item for item in data if "pull_request" not in item]
