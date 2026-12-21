"""Aggregate all feeds into a daily Markdown digest and daily_metrics.csv."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import (
    DATA_DIR,
    DIGESTS_DIR,
    compute_content_hash,
    count_keyword_hits,
    load_config,
    load_json,
    md_escape,
    read_csv_rows,
    save_json,
    truncate,
    utc_date,
    utc_hour_label,
    utc_iso,
    write_text,
)

METRICS_CSV = DATA_DIR / "stats" / "daily_metrics.csv"
METRICS_META = DATA_DIR / "stats" / "summary.json"

CSV_FIELDS = [
    "date",
    "updated_at",
    "hn_avg_score",
    "hn_total_comments",
    "gh_repos_tracked",
    "gh_top_stars",
    "arxiv_papers",
    "kev_total",
    "gh_advisories",
    "top_keyword",
]


def _upsert_daily_metric(row: dict[str, Any]) -> list[dict[str, str]]:
    existing = read_csv_rows(METRICS_CSV)
    updated = False
    for i, r in enumerate(existing):
        if r.get("date") == row["date"]:
            existing[i] = {k: str(row.get(k, "")) for k in CSV_FIELDS}
            updated = True
            break
    if not updated:
        existing.append({k: str(row.get(k, "")) for k in CSV_FIELDS})
    existing.sort(key=lambda r: r.get("date", ""))

    # Rewrite cleanly
    lines = [",".join(CSV_FIELDS)]
    for r in existing:
        escaped = []
        for k in CSV_FIELDS:
            val = str(r.get(k, "")).replace('"', '""')
            if any(c in val for c in (",", '"', "\n")):
                val = f'"{val}"'
            escaped.append(val)
        lines.append(",".join(escaped))
    write_text(METRICS_CSV, "\n".join(lines) + "\n")
    return existing


def main() -> int:
    cfg = load_config()
    keywords = cfg.get("keywords", [])

    hn = load_json(DATA_DIR / "hackernews" / "latest.json", {}) or {}
    gh = load_json(DATA_DIR / "github_radar" / "latest.json", {}) or {}
    ax = load_json(DATA_DIR / "arxiv" / "latest.json", {}) or {}
    sec = load_json(DATA_DIR / "security" / "latest.json", {}) or {}

    today = utc_date()
    digest_path = DIGESTS_DIR / f"{today}.md"

    # Cross-feed keyword trend analysis
    corpus: list[str] = []
    for s in hn.get("top", []) + hn.get("show", []):
        corpus.append(s.get("title", ""))
    for repos in (gh.get("categories") or {}).values():
        for r in repos:
            corpus.append(f"{r.get('full_name', '')} {r.get('description', '')}")
    for p in ax.get("papers", []):
        corpus.append(p.get("title", ""))
    for v in sec.get("cisa_kev", []):
        corpus.append(f"{v.get('vendor', '')} {v.get('product', '')} {v.get('name', '')}")

    kw_hits = count_keyword_hits(corpus, keywords)
    top_kw = next(iter(kw_hits.keys()), "N/A")

    hn_stats = hn.get("stats") or {}
    gh_stats = gh.get("stats") or {}
    ax_stats = ax.get("stats") or {}
    sec_stats = sec.get("stats") or {}

    digest_basis = {
        "date": today,
        "hn": hn.get("content_hash"),
        "gh": gh.get("content_hash"),
        "ax": ax.get("content_hash"),
        "sec": sec.get("content_hash"),
    }
    digest_hash = compute_content_hash(digest_basis)
    prev_summary = load_json(METRICS_META, {}) or {}
    if prev_summary.get("digest_hash") == digest_hash and digest_path.exists():
        print("NO_CHANGE: Daily digest already up to date.")
        return 0

    now_iso = utc_iso()
    label = utc_hour_label()

    metric_row = {
        "date": today,
        "updated_at": now_iso,
        "hn_avg_score": hn_stats.get("avg_top_score", 0),
        "hn_total_comments": hn_stats.get("total_comments", 0),
        "gh_repos_tracked": gh_stats.get("total_repos", 0),
        "gh_top_stars": gh_stats.get("top_repo_stars", 0),
        "arxiv_papers": ax_stats.get("paper_count", 0),
        "kev_total": sec_stats.get("kev_total_catalog", 0),
        "gh_advisories": sec_stats.get("gh_advisories_count", 0),
        "top_keyword": top_kw,
    }
    all_metrics = _upsert_daily_metric(metric_row)

    # Render daily digest
    kw_badges = " · ".join(f"`{k}` **{v}**" for k, v in list(kw_hits.items())[:12]) or "None"
    lines = [
        f"# Daily Tech & AI Intelligence Digest — {today}",
        "",
        f"> Generated: **{label}** (`{now_iso}`)",
        "",
        "## Snapshot Metrics",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Hacker News Avg Top Score | **{metric_row['hn_avg_score']}** ({metric_row['hn_total_comments']} comments) |",
        f"| Rising GitHub Repos Tracked | **{metric_row['gh_repos_tracked']}** (top: {metric_row['gh_top_stars']}★) |",
        f"| Latest arXiv Papers Indexed | **{metric_row['arxiv_papers']}** |",
        f"| CISA KEV Total Catalog | **{metric_row['kev_total']}** CVEs |",
        f"| Cross-Feed Top Topic | `{top_kw}` |",
        "",
        f"**Trending Terms Across Feeds:** {kw_badges}",
        "",
        "## Top 5 Hacker News Stories",
        "",
    ]
    for s in hn.get("top", [])[:5]:
        lines.append(
            f"- [{md_escape(truncate(s['title'], 95))}]({s['url']}) — "
            f"**{s['score']} pts**, {s['comments']} comments ([HN]({s['hn_url']}))"
        )

    lines.extend(["", "## Top Rising GitHub Repositories", ""])
    shown = 0
    for cat_name, repos in (gh.get("categories") or {}).items():
        if repos:
            r = repos[0]
            lines.append(
                f"- **{cat_name}:** [{md_escape(r['full_name'])}]({r['url']}) "
                f"({r['stars']}★, `{r['language']}`) — {md_escape(truncate(r['description'], 95))}"
            )
            shown += 1
    if not shown:
        lines.append("- *No GitHub radar data yet.*")

    lines.extend(["", "## Latest arXiv CS/AI Papers", ""])
    for p in ax.get("papers", [])[:5]:
        lines.append(
            f"- `{p['primary_category']}` [{md_escape(truncate(p['title'], 95))}]({p['url']}) "
            f"— *{p['authors']}* ({p['published']})"
        )

    lines.extend(["", "## Critical Security Alerts", ""])
    for v in sec.get("cisa_kev", [])[:5]:
        lines.append(
            f"- **[{v['cve_id']}]({v['url']})** ({v['date_added']}) — "
            f"{md_escape(v['vendor'])} {md_escape(v['product'])}: {md_escape(truncate(v['name'], 85))}"
        )

    lines.extend(
        [
            "",
            "---",
            "*Browse live feeds: [Hacker News](../feeds/hackernews.md) · "
            "[GitHub Radar](../feeds/github_radar.md) · "
            "[arXiv](../feeds/arxiv.md) · "
            "[Security](../feeds/security.md)*",
            "",
        ]
    )

    write_text(digest_path, "\n".join(lines))

    # Count total recorded history snapshots across all feeds
    total_snapshots = sum(
        len(read_csv_rows(DATA_DIR / name / "history.csv"))
        for name in ("hackernews", "github_radar", "arxiv", "security")
    )
    summary = {
        "updated_at": now_iso,
        "updated_label": label,
        "digest_date": today,
        "digest_hash": digest_hash,
        "days_tracked": len(all_metrics),
        "total_snapshots": total_snapshots,
        "top_keywords": dict(list(kw_hits.items())[:12]),
        "latest_metrics": metric_row,
    }
    save_json(METRICS_META, summary)
    print(f"UPDATED: Digest {today} — {total_snapshots} total snapshots, top keyword: {top_kw}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
