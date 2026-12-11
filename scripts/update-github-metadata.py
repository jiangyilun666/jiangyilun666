#!/usr/bin/env python3
"""Update the GitHub repository metadata that the API token could not change.

Run with a token that has Administration/Metadata write permission:

    GITHUB_TOKEN=github_pat_... python scripts/update-github-metadata.py

The script is idempotent and only writes the fields listed below.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
OWNER = "jiangyilun666"


def request(method: str, path: str, payload: dict[str, object]) -> None:
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        API + path,
        data=body,
        method=method,
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            print(f"{method} {path}: HTTP {response.status}")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise SystemExit(f"{method} {path}: HTTP {exc.code}: {detail}") from exc


def main() -> int:
    if not os.environ.get("GITHUB_TOKEN"):
        print("GITHUB_TOKEN is required", file=sys.stderr)
        return 2

    request(
        "PATCH",
        f"/repos/{OWNER}/{OWNER}",
        {
            "description": (
                "Building the Agent Trust Stack. Zero-dependency trust "
                "infrastructure for the Agentic Economy."
            )
        },
    )
    request(
        "PUT",
        f"/repos/{OWNER}/{OWNER}/topics",
        {
            "names": [
                "agentic-economy",
                "ai-agents",
                "agentic-workflow",
                "supply-chain",
                "ai-security",
                "zero-dependency",
            ]
        },
    )
    request(
        "PATCH",
        f"/repos/{OWNER}/agent-contract",
        {
            "description": (
                "Agent Semantic Middleware. MCP adapter, bounded formal "
                "verification, and runtime guards."
            )
        },
    )
    request(
        "PUT",
        f"/repos/{OWNER}/agent-supply/topics",
        {
            "names": [
                "ai-agents",
                "manifest",
                "python",
                "security-audit",
                "static-analysis",
                "supply-chain",
                "zero-dependency",
                "ed25519",
                "typosquatting",
            ]
        },
    )
    print("Metadata updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
