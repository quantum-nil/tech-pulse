"""Fetch Hacker News Top, Show HN, and Ask HN stories into JSON, CSV, and Markdown."""

from __future__ import annotations

import concurrent.futures
import sys
from pathlib import Path
from typing import Any

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import (
    DATA_DIR,
    FEEDS_DIR,
    append_csv_row,
    compute_content_hash,
    count_keyword_hits,
    extract_domain,
    fetch_json,
    load_config,
    load_json,
    md_escape,
    save_json,
    truncate,
    utc_hour_label,
    utc_iso,
    write_text,
)

HN_BASE = "https://hacker-news.firebaseio.com/v0"
OUT_JSON = DATA_DIR / "hackernews" / "latest.json"
OUT_CSV = DATA_DIR / "hackernews" / "history.csv"
OUT_MD = FEEDS_DIR / "hackernews.md"

CSV_FIELDS = [
    "timestamp",
    "content_hash",
    "top_count",
    "avg_top_score",
    "max_top_score",
    "total_comments",
    "top_story_id",
    "top_story_title",
    "top_keyword",
]


def _fetch_item(item_id: int) -> dict[str, Any] | None:
    try:
        item = fetch_json(f"{HN_BASE}/item/{item_id}.json", timeout=15)
        if not item or item.get("deleted") or item.get("dead"):
            return None
        item_url = item.get("url") or f"https://news.ycombinator.com/item?id={item_id}"
        return {
            "id": item_id,
            "title": (item.get("title") or "").strip(),
            "url": item_url,
            "hn_url": f"https://news.ycombinator.com/item?id={item_id}",
            "domain": extract_domain(item_url),
            "by": item.get("by", ""),
            "score": int(item.get("score") or 0),
            "comments": int(item.get("descendants") or 0),
            "time": int(item.get("time") or 0),
        }
    except Exception:
        return None


def _fetch_feed(endpoint: str, limit: int) -> list[dict[str, Any]]:
    ids = fetch_json(f"{HN_BASE}/{endpoint}.json", timeout=20)
    if not isinstance(ids, list):
        return []
    candidates = ids[: max(limit * 2, limit + 10)]
    results: dict[int, dict[str, Any]] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        future_map = {pool.submit(_fetch_item, int(i)): int(i) for i in candidates}
        for fut in concurrent.futures.as_completed(future_map):
            item = fut.result()
            if item and item.get("title"):
                results[item["id"]] = item
    ordered = [results[int(i)] for i in candidates if int(i) in results]
    return ordered[:limit]


def _render_table(items: list[dict[str, Any]]) -> str:
    lines = [
        "| # | Story | Source | Points | Comments |",
        "|---:|---|---|---:|---:|",
    ]
    for idx, s in enumerate(items, start=1):
        title = md_escape(truncate(s["title"], 90))
        domain = md_escape(s["domain"])
        lines.append(
            f"| {idx} | [{title}]({s['url']}) ([HN]({s['hn_url']})) "
            f"| `{domain}` | {s['score']} | {s['comments']} |"
        )
    return "\n".join(lines)


def _render_markdown(payload: dict[str, Any]) -> str:
    stats = payload["stats"]
    kw_line = ", ".join(f"`{k}` ({v})" for k, v in list(payload["keywords"].items())[:10]) or "None"
    parts = [
        "# Hacker News Pulse",
        "",
        f"> Last updated: **{payload['updated_label']}** (`{payload['updated_at']}`)",
        "",
        f"- **Top Stories:** {stats['top_count']} | **Avg Score:** {stats['avg_top_score']} | "
        f"**Max Score:** {stats['max_top_score']} | **Total Comments:** {stats['total_comments']}",
        f"- **Trending Keywords:** {kw_line}",
        "",
        "## Top Stories",
        "",
        _render_table(payload["top"]),
        "",
        "## Show HN",
        "",
        _render_table(payload["show"]),
        "",
        "## Ask HN",
        "",
        _render_table(payload["ask"]),
        "",
        "---",
        "*Data source: Official [Hacker News API](https://github.com/HackerNews/API).*",
        "",
    ]
    return "\n".join(parts)


def main() -> int:
    cfg = load_config()
    hn_cfg = cfg["hackernews"]
    keywords = cfg.get("keywords", [])

    top = _fetch_feed("topstories", int(hn_cfg.get("top_limit", 15)))
    show = _fetch_feed("showstories", int(hn_cfg.get("show_limit", 10)))
    ask = _fetch_feed("askstories", int(hn_cfg.get("ask_limit", 10)))

    if not top:
        print("ERROR: Failed to fetch Hacker News top stories.", file=sys.stderr)
        return 1

    # Hash story IDs + titles + rounded scores so genuine movement triggers an update
    hash_basis = {
        "top": [(s["id"], s["title"], s["score"], s["comments"]) for s in top],
        "show": [(s["id"], s["score"]) for s in show],
        "ask": [(s["id"], s["score"]) for s in ask],
    }
    content_hash = compute_content_hash(hash_basis)
    prev = load_json(OUT_JSON, {}) or {}

    if prev.get("content_hash") == content_hash:
        print("NO_CHANGE: Hacker News feed unchanged.")
        return 0

    titles = [s["title"] for s in top + show + ask]
    kw_hits = count_keyword_hits(titles, keywords)
    avg_score = round(sum(s["score"] for s in top) / max(len(top), 1), 1)
    max_score = max((s["score"] for s in top), default=0)
    total_comments = sum(s["comments"] for s in top)
    top_story = top[0]
    top_kw = next(iter(kw_hits.keys()), "")

    now_iso = utc_iso()
    payload = {
        "source": "hackernews",
        "updated_at": now_iso,
        "updated_label": utc_hour_label(),
        "content_hash": content_hash,
        "stats": {
            "top_count": len(top),
            "show_count": len(show),
            "ask_count": len(ask),
            "avg_top_score": avg_score,
            "max_top_score": max_score,
            "total_comments": total_comments,
        },
        "keywords": kw_hits,
        "top": top,
        "show": show,
        "ask": ask,
    }

    save_json(OUT_JSON, payload)
    write_text(OUT_MD, _render_markdown(payload))
    append_csv_row(
        OUT_CSV,
        CSV_FIELDS,
        {
            "timestamp": now_iso,
            "content_hash": content_hash,
            "top_count": len(top),
            "avg_top_score": avg_score,
            "max_top_score": max_score,
            "total_comments": total_comments,
            "top_story_id": top_story["id"],
            "top_story_title": top_story["title"],
            "top_keyword": top_kw,
        },
    )

    print(
        f"UPDATED: Hacker News snapshot — #1: {truncate(top_story['title'], 60)} "
        f"({top_story['score']} pts, {total_comments} total comments)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
