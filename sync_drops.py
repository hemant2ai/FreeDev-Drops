"""Discover trending open-source free-API & free-for-dev resources from GitHub."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USER_AGENT = "FreeDev-Drops-Bot/1.0 (+https://github.com/hemant2ai/FreeDev-Drops)"

GITHUB_DISCOVERY_QUERIES: tuple[tuple[str, str], ...] = (
    ("Free APIs", "topic:free-api stars:>1000"),
    ("Free Dev Tools", "topic:free-for-dev stars:>1000"),
)


def _fetch_json(url: str, timeout: int = 10) -> Any:
    headers = {"User-Agent": USER_AGENT, "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def sync_oss_radar(fetch_fn: Any = _fetch_json) -> tuple[list[dict[str, object]], list[str]]:
    """Fetch top open-source free API & developer-tool collections from GitHub."""
    by_name: dict[str, dict[str, object]] = {}
    warnings: list[str] = []

    for label, query in GITHUB_DISCOVERY_QUERIES:
        encoded = urllib.parse.quote(query, safe="")
        url = f"https://api.github.com/search/repositories?q={encoded}&sort=stars&order=desc&per_page=15"
        try:
            payload = fetch_fn(url)
            for item in payload.get("items", []):
                full_name = str(item.get("full_name") or "").strip()
                if not full_name:
                    continue
                by_name[full_name.lower()] = {
                    "full_name": full_name,
                    "category": label,
                    "stars": int(item.get("stargazers_count") or 0),
                    "description": str(item.get("description") or "").strip()[:180],
                    "url": str(item.get("html_url") or f"https://github.com/{full_name}"),
                    "updated_at": str(item.get("pushed_at") or "")[:10],
                }
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
            warnings.append(f"OSS Radar ({label}): {exc}")

    ranked = sorted(by_name.values(), key=lambda x: int(x["stars"]), reverse=True)
    return ranked, warnings


def write_oss_radar(output_path: Path, items: list[dict[str, object]]) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total": len(items),
        "items": items,
    }
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
