"""Fetch latest computer science & AI research papers from the arXiv Atom API."""

from __future__ import annotations

import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import (
    DATA_DIR,
    FEEDS_DIR,
    append_csv_row,
    compute_content_hash,
    fetch_url,
    load_config,
    load_json,
    md_escape,
    save_json,
    truncate,
    utc_hour_label,
    utc_iso,
    write_text,
)

ATOM_NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
OUT_JSON = DATA_DIR / "arxiv" / "latest.json"
OUT_CSV = DATA_DIR / "arxiv" / "history.csv"
OUT_MD = FEEDS_DIR / "arxiv.md"

CSV_FIELDS = [
    "timestamp",
    "content_hash",
    "paper_count",
    "categories",
    "latest_paper_id",
    "latest_paper_title",
]


def _fetch_papers(categories: list[str], max_results: int) -> list[dict[str, Any]]:
    cat_query = "+OR+".join(f"cat:{c}" for c in categories)
    url = (
        f"https://export.arxiv.org/api/query"
        f"?search_query={cat_query}&sortBy=submittedDate&sortOrder=descending"
        f"&start=0&max_results={max_results}"
    )
    raw = fetch_url(url, timeout=30)
    root = ET.fromstring(raw)

    papers: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        entry_id = (entry.findtext("atom:id", "", ATOM_NS) or "").strip()
        short_id = entry_id.rstrip("/").split("/")[-1]
        title = " ".join((entry.findtext("atom:title", "", ATOM_NS) or "").split())
        summary = " ".join((entry.findtext("atom:summary", "", ATOM_NS) or "").split())
        published = (entry.findtext("atom:published", "", ATOM_NS) or "")[:10]
        updated = (entry.findtext("atom:updated", "", ATOM_NS) or "")[:10]

        authors = [
            (a.findtext("atom:name", "", ATOM_NS) or "").strip()
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        authors_display = ", ".join(authors[:4]) + (" et al." if len(authors) > 4 else "")

        cats = [
            c.attrib.get("term", "")
            for c in entry.findall("atom:category", ATOM_NS)
            if c.attrib.get("term")
        ]
        primary_cat = cats[0] if cats else ""

        papers.append(
            {
                "id": short_id,
                "title": title,
                "url": entry_id,
                "pdf_url": f"https://arxiv.org/pdf/{short_id}.pdf",
                "authors": authors_display,
                "primary_category": primary_cat,
                "categories": cats[:4],
                "published": published,
                "updated": updated,
                "summary": truncate(summary, 280),
            }
        )
    return papers


def _render_markdown(payload: dict[str, Any]) -> str:
    cats = ", ".join(f"`{c}`" for c in payload["tracked_categories"])
    lines = [
        "# arXiv CS & AI Research Pulse",
        "",
        f"> Last updated: **{payload['updated_label']}** (`{payload['updated_at']}`)",
        "",
        f"Tracked categories: {cats} · Showing **{len(payload['papers'])}** latest submissions.",
        "",
        "| Date | Cat | Paper | Authors |",
        "|---|---|---|---|",
    ]
    for p in payload["papers"]:
        title = md_escape(truncate(p["title"], 95))
        authors = md_escape(truncate(p["authors"], 45))
        lines.append(
            f"| {p['published']} | `{p['primary_category']}` | "
            f"[{title}]({p['url']}) ([PDF]({p['pdf_url']})) | {authors} |"
        )
    lines.append("")
    lines.append("## Highlights & Abstracts")
    lines.append("")
    for p in payload["papers"][:8]:
        lines.append(f"### [{md_escape(p['title'])}]({p['url']})")
        lines.append(f"*`{p['primary_category']}` · {p['published']} · {p['authors']}*")
        lines.append("")
        lines.append(f"> {p['summary']}")
        lines.append("")
    lines.extend(
        [
            "---",
            "*Data source: [arXiv Export API](https://info.arxiv.org/help/api/index.html).*",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    cfg = load_config()
    ax_cfg = cfg["arxiv"]
    categories = ax_cfg.get("categories", ["cs.AI", "cs.LG", "cs.CL"])
    max_results = int(ax_cfg.get("max_results", 20))

    papers = _fetch_papers(categories, max_results)
    if not papers:
        print("ERROR: Failed to fetch arXiv papers.", file=sys.stderr)
        return 1

    hash_basis = [(p["id"], p["updated"]) for p in papers]
    content_hash = compute_content_hash(hash_basis)
    prev = load_json(OUT_JSON, {}) or {}

    if prev.get("content_hash") == content_hash:
        print("NO_CHANGE: arXiv feed unchanged.")
        return 0

    now_iso = utc_iso()
    latest = papers[0]
    payload = {
        "source": "arxiv",
        "updated_at": now_iso,
        "updated_label": utc_hour_label(),
        "content_hash": content_hash,
        "tracked_categories": categories,
        "stats": {
            "paper_count": len(papers),
            "latest_date": latest["published"],
            "latest_paper_id": latest["id"],
        },
        "papers": papers,
    }

    save_json(OUT_JSON, payload)
    write_text(OUT_MD, _render_markdown(payload))
    append_csv_row(
        OUT_CSV,
        CSV_FIELDS,
        {
            "timestamp": now_iso,
            "content_hash": content_hash,
            "paper_count": len(papers),
            "categories": ";".join(categories),
            "latest_paper_id": latest["id"],
            "latest_paper_title": latest["title"],
        },
    )

    print(f"UPDATED: arXiv digest — {len(papers)} papers (latest: {truncate(latest['title'], 55)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
