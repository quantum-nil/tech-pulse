"""Fetch rising newly-created GitHub repositories across tech categories."""

from __future__ import annotations

import argparse
import sys
import urllib.parse
from datetime import timedelta
from pathlib import Path
from typing import Any

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import (
    DATA_DIR,
    FEEDS_DIR,
    append_csv_row,
    compute_content_hash,
    fetch_json,
    github_headers,
    load_config,
    load_json,
    md_escape,
    save_json,
    truncate,
    utc_hour_label,
    utc_iso,
    utc_now,
    write_text,
)

OUT_JSON = DATA_DIR / "github_radar" / "latest.json"
OUT_CSV = DATA_DIR / "github_radar" / "history.csv"
OUT_MD = FEEDS_DIR / "github_radar.md"

CSV_FIELDS = [
    "timestamp",
    "content_hash",
    "categories_updated",
    "total_repos",
    "top_repo",
    "top_repo_stars",
]


def _search_repos(query: str, limit: int) -> list[dict[str, Any]]:
    encoded = urllib.parse.quote(query, safe="")
    url = (
        f"https://api.github.com/search/repositories"
        f"?q={encoded}&sort=stars&order=desc&per_page={limit}"
    )
    data = fetch_json(url, headers=github_headers(), timeout=25)
    items = data.get("items") or []
    repos: list[dict[str, Any]] = []
    for r in items[:limit]:
        repos.append(
            {
                "full_name": r.get("full_name", ""),
                "url": r.get("html_url", ""),
                "description": truncate(r.get("description") or "No description provided.", 140),
                "language": r.get("language") or "—",
                "stars": int(r.get("stargazers_count") or 0),
                "forks": int(r.get("forks_count") or 0),
                "open_issues": int(r.get("open_issues_count") or 0),
                "created_at": (r.get("created_at") or "")[:10],
                "topics": (r.get("topics") or [])[:5],
            }
        )
    return repos


def _render_markdown(payload: dict[str, Any]) -> str:
    lines = [
        "# GitHub Open-Source Radar",
        "",
        f"> Last updated: **{payload['updated_label']}** (`{payload['updated_at']}`)",
        "",
        f"Tracking newly created rising repositories from the last **{payload['lookback_days']} days**.",
        "",
    ]
    for cat_name, repos in payload["categories"].items():
        lines.append(f"## {cat_name}")
        lines.append("")
        if not repos:
            lines.append("*No repositories matched this cycle.*")
            lines.append("")
            continue
        lines.append("| Repository | Description | Language | Stars | Forks | Created |")
        lines.append("|---|---|---|---:|---:|---|")
        for r in repos:
            name = md_escape(r["full_name"])
            desc = md_escape(r["description"])
            lang = md_escape(r["language"])
            lines.append(
                f"| [{name}]({r['url']}) | {desc} | `{lang}` | {r['stars']} | {r['forks']} | {r['created_at']} |"
            )
        lines.append("")
    lines.extend(
        [
            "---",
            "*Data source: Official [GitHub REST Search API](https://docs.github.com/en/rest/search/search).*",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch rising GitHub repos.")
    parser.add_argument(
        "--category",
        type=str,
        default=None,
        help="Optional single category name to refresh (e.g. 'AI & ML').",
    )
    args = parser.parse_args()

    cfg = load_config()
    radar_cfg = cfg["github_radar"]
    lookback_days = int(radar_cfg.get("lookback_days", 14))
    since_date = (utc_now() - timedelta(days=lookback_days)).strftime("%Y-%m-%d")

    prev = load_json(OUT_JSON, {}) or {}
    categories_data: dict[str, list[dict[str, Any]]] = dict(prev.get("categories") or {})

    targets = radar_cfg["categories"]
    if args.category:
        targets = [c for c in targets if c["name"].lower() == args.category.lower()]
        if not targets:
            print(f"ERROR: Unknown category '{args.category}'.", file=sys.stderr)
            return 1

    updated_names: list[str] = []
    for cat in targets:
        query = cat["query"].format(since=since_date)
        limit = int(cat.get("limit", 10))
        try:
            repos = _search_repos(query, limit)
            if repos:
                categories_data[cat["name"]] = repos
                updated_names.append(cat["name"])
        except Exception as exc:
            print(f"WARN: Failed category '{cat['name']}': {exc}", file=sys.stderr)

    if not updated_names:
        print("NO_CHANGE: No GitHub radar categories fetched successfully.")
        return 0

    hash_basis = {
        k: [(r["full_name"], r["stars"]) for r in v]
        for k, v in sorted(categories_data.items())
    }
    content_hash = compute_content_hash(hash_basis)
    if prev.get("content_hash") == content_hash:
        print("NO_CHANGE: GitHub radar unchanged.")
        return 0

    all_repos = [r for repos in categories_data.values() for r in repos]
    top_repo = max(all_repos, key=lambda x: x["stars"], default={"full_name": "", "stars": 0})
    now_iso = utc_iso()

    payload = {
        "source": "github_radar",
        "updated_at": now_iso,
        "updated_label": utc_hour_label(),
        "lookback_days": lookback_days,
        "content_hash": content_hash,
        "stats": {
            "categories_count": len(categories_data),
            "total_repos": len(all_repos),
            "top_repo": top_repo["full_name"],
            "top_repo_stars": top_repo["stars"],
        },
        "categories": categories_data,
    }

    save_json(OUT_JSON, payload)
    write_text(OUT_MD, _render_markdown(payload))
    append_csv_row(
        OUT_CSV,
        CSV_FIELDS,
        {
            "timestamp": now_iso,
            "content_hash": content_hash,
            "categories_updated": "; ".join(updated_names),
            "total_repos": len(all_repos),
            "top_repo": top_repo["full_name"],
            "top_repo_stars": top_repo["stars"],
        },
    )

    print(
        f"UPDATED: GitHub Radar ({', '.join(updated_names)}) — "
        f"top: {top_repo['full_name']} ({top_repo['stars']}★)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
