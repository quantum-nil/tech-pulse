"""Render README.md dashboard from live feed JSON snapshots and summary stats."""

from __future__ import annotations

import sys
from pathlib import Path

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import (
    DATA_DIR,
    DIGESTS_DIR,
    ROOT_DIR,
    load_json,
    md_escape,
    truncate,
    write_text,
)

README_PATH = ROOT_DIR / "README.md"


def main() -> int:
    summary = load_json(DATA_DIR / "stats" / "summary.json", {}) or {}
    hn = load_json(DATA_DIR / "hackernews" / "latest.json", {}) or {}
    gh = load_json(DATA_DIR / "github_radar" / "latest.json", {}) or {}
    ax = load_json(DATA_DIR / "arxiv" / "latest.json", {}) or {}
    sec = load_json(DATA_DIR / "security" / "latest.json", {}) or {}

    updated_label = summary.get("updated_label", "Not run yet")
    today = summary.get("digest_date", "")
    total_snapshots = summary.get("total_snapshots", 0)
    days_tracked = summary.get("days_tracked", 0)
    metrics = summary.get("latest_metrics") or {}

    digests = sorted(DIGESTS_DIR.glob("*.md"), reverse=True)[:7]
    digest_links = (
        " · ".join(f"[{d.stem}](digests/{d.name})" for d in digests)
        if digests
        else "*None yet*"
    )

    lines = [
        "# Tech & AI Pulse",
        "",
        "An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. "
        "It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:",
        "",
        "- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)",
        "- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud",
        "- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`",
        "- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories",
        "",
        f"> **Last Refreshed:** `{updated_label}` · **Days Tracked:** `{days_tracked}` · **Total Snapshots:** `{total_snapshots}`",
        "",
        "## Live Trend Dashboard",
        "",
        "![Tech & AI Pulse Trends](data/stats/trend_chart.svg)",
        "",
        "## Quick Navigation",
        "",
        "| Feed | Latest Update | Summary | Raw Data |",
        "|---|---|---|---|",
        f"| [Hacker News](feeds/hackernews.md) | `{hn.get('updated_label', '—')}` | Avg score `{metrics.get('hn_avg_score', 0)}` · `{metrics.get('hn_total_comments', 0)}` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |",
        f"| [GitHub Radar](feeds/github_radar.md) | `{gh.get('updated_label', '—')}` | `{metrics.get('gh_repos_tracked', 0)}` repos · top `{metrics.get('gh_top_stars', 0)}★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |",
        f"| [arXiv Research](feeds/arxiv.md) | `{ax.get('updated_label', '—')}` | `{metrics.get('arxiv_papers', 0)}` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |",
        f"| [Security Alerts](feeds/security.md) | `{sec.get('updated_label', '—')}` | `{metrics.get('kev_total', 0)}` KEV CVEs · `{metrics.get('gh_advisories', 0)}` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |",
        "",
        f"**Recent Daily Digests:** {digest_links}",
        "",
        "## Current Highlights",
        "",
        "### Top Hacker News Stories",
        "",
    ]
    for s in hn.get("top", [])[:5]:
        lines.append(
            f"- [{md_escape(truncate(s['title'], 95))}]({s['url']}) — "
            f"**{s['score']} pts**, {s['comments']} comments ([HN]({s['hn_url']}))"
        )

    lines.extend(["", "### Rising GitHub Repositories", ""])
    for cat_name, repos in (gh.get("categories") or {}).items():
        if repos:
            r = repos[0]
            lines.append(
                f"- **{cat_name}:** [{md_escape(r['full_name'])}]({r['url']}) "
                f"({r['stars']}★, `{r['language']}`) — {md_escape(truncate(r['description'], 90))}"
            )

    lines.extend(["", "### Latest arXiv Preprints", ""])
    for p in ax.get("papers", [])[:5]:
        lines.append(
            f"- `{p['primary_category']}` [{md_escape(truncate(p['title'], 95))}]({p['url']}) "
            f"([PDF]({p['pdf_url']})) — {p['published']}"
        )

    lines.extend(["", "### Latest Exploited Vulnerabilities (CISA KEV)", ""])
    for v in sec.get("cisa_kev", [])[:5]:
        lines.append(
            f"- **[{v['cve_id']}]({v['url']})** ({v['date_added']}) — "
            f"{md_escape(v['vendor'])} {md_escape(v['product'])}: {md_escape(truncate(v['name'], 85))}"
        )

    lines.extend(
        [
            "",
            "---",
            "",
            "## How It Works",
            "",
            "- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.",
            "- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).",
            "- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.",
            "- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.",
            "",
        ]
    )

    write_text(README_PATH, "\n".join(lines))
    print(f"UPDATED: README.md dashboard (digest: {today or 'none'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
