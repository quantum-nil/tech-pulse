"""Fetch CISA Known Exploited Vulnerabilities (KEV) and GitHub Security Advisories."""

from __future__ import annotations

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
    fetch_json,
    github_headers,
    load_config,
    load_json,
    md_escape,
    save_json,
    truncate,
    utc_hour_label,
    utc_iso,
    write_text,
)

CISA_KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
GH_ADVISORIES_URL = "https://api.github.com/advisories"

OUT_JSON = DATA_DIR / "security" / "latest.json"
OUT_CSV = DATA_DIR / "security" / "history.csv"
OUT_MD = FEEDS_DIR / "security.md"

CSV_FIELDS = [
    "timestamp",
    "content_hash",
    "kev_total_catalog",
    "latest_kev_cve",
    "gh_advisories_count",
    "latest_ghsa_id",
]


def _fetch_cisa_kev(limit: int) -> tuple[int, list[dict[str, Any]]]:
    data = fetch_json(CISA_KEV_URL, timeout=25)
    vulns = data.get("vulnerabilities") or []
    total = len(vulns)
    sorted_vulns = sorted(vulns, key=lambda v: v.get("dateAdded", ""), reverse=True)[:limit]
    items = []
    for v in sorted_vulns:
        cve_id = v.get("cveID", "")
        items.append(
            {
                "cve_id": cve_id,
                "url": f"https://nvd.nist.gov/vuln/detail/{cve_id}" if cve_id else "",
                "vendor": v.get("vendorProject", ""),
                "product": v.get("product", ""),
                "name": truncate(v.get("vulnerabilityName", ""), 100),
                "date_added": v.get("dateAdded", ""),
                "due_date": v.get("dueDate", ""),
                "ransomware": v.get("knownRansomwareCampaignUse", "Unknown"),
            }
        )
    return total, items


def _fetch_gh_advisories(limit: int) -> list[dict[str, Any]]:
    url = f"{GH_ADVISORIES_URL}?per_page={limit}"
    data = fetch_json(url, headers=github_headers(), timeout=25)
    if not isinstance(data, list):
        return []
    items = []
    for a in data[:limit]:
        ghsa_id = a.get("ghsa_id", "")
        items.append(
            {
                "ghsa_id": ghsa_id,
                "cve_id": a.get("cve_id") or "",
                "severity": (a.get("severity") or "unknown").upper(),
                "summary": truncate(a.get("summary") or "No summary", 110),
                "url": a.get("html_url") or f"https://github.com/advisories/{ghsa_id}",
                "published_at": (a.get("published_at") or "")[:10],
            }
        )
    return items


def _render_markdown(payload: dict[str, Any]) -> str:
    stats = payload["stats"]
    lines = [
        "# Security Advisories & KEV Pulse",
        "",
        f"> Last updated: **{payload['updated_label']}** (`{payload['updated_at']}`)",
        "",
        f"- **CISA KEV Catalog Size:** {stats['kev_total_catalog']} known exploited CVEs",
        f"- **Latest GitHub Advisories Tracked:** {stats['gh_advisories_count']}",
        "",
        "## Recent CISA Known Exploited Vulnerabilities (KEV)",
        "",
        "| Date Added | CVE | Vendor / Product | Summary | Ransomware? |",
        "|---|---|---|---|---|",
    ]
    for v in payload["cisa_kev"]:
        vendor_prod = md_escape(f"{v['vendor']} {v['product']}".strip())
        name = md_escape(v["name"])
        lines.append(
            f"| {v['date_added']} | [{v['cve_id']}]({v['url']}) | {vendor_prod} | {name} | {v['ransomware']} |"
        )
    lines.extend(
        [
            "",
            "## Recent GitHub Security Advisories",
            "",
            "| Published | GHSA | Severity | Summary |",
            "|---|---|---|---|",
        ]
    )
    for a in payload["gh_advisories"]:
        summary = md_escape(a["summary"])
        lines.append(
            f"| {a['published_at']} | [{a['ghsa_id']}]({a['url']}) | `{a['severity']}` | {summary} |"
        )
    lines.extend(
        [
            "",
            "---",
            "*Data sources: [CISA KEV Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) & [GitHub Advisory Database](https://github.com/advisories).*",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    cfg = load_config()
    sec_cfg = cfg["security"]
    kev_limit = int(sec_cfg.get("kev_limit", 15))
    gh_limit = int(sec_cfg.get("gh_advisories_limit", 15))

    kev_total, kev_items = 0, []
    gh_items = []

    try:
        kev_total, kev_items = _fetch_cisa_kev(kev_limit)
    except Exception as exc:
        print(f"WARN: CISA KEV fetch failed: {exc}", file=sys.stderr)

    try:
        gh_items = _fetch_gh_advisories(gh_limit)
    except Exception as exc:
        print(f"WARN: GitHub Advisories fetch failed: {exc}", file=sys.stderr)

    if not kev_items and not gh_items:
        print("ERROR: Failed to fetch any security feeds.", file=sys.stderr)
        return 1

    hash_basis = {
        "kev_total": kev_total,
        "kev_ids": [v["cve_id"] for v in kev_items],
        "ghsa_ids": [a["ghsa_id"] for a in gh_items],
    }
    content_hash = compute_content_hash(hash_basis)
    prev = load_json(OUT_JSON, {}) or {}

    if prev.get("content_hash") == content_hash:
        print("NO_CHANGE: Security advisories unchanged.")
        return 0

    now_iso = utc_iso()
    latest_cve = kev_items[0]["cve_id"] if kev_items else ""
    latest_ghsa = gh_items[0]["ghsa_id"] if gh_items else ""

    payload = {
        "source": "security",
        "updated_at": now_iso,
        "updated_label": utc_hour_label(),
        "content_hash": content_hash,
        "stats": {
            "kev_total_catalog": kev_total,
            "gh_advisories_count": len(gh_items),
            "latest_kev_cve": latest_cve,
            "latest_ghsa_id": latest_ghsa,
        },
        "cisa_kev": kev_items,
        "gh_advisories": gh_items,
    }

    save_json(OUT_JSON, payload)
    write_text(OUT_MD, _render_markdown(payload))
    append_csv_row(
        OUT_CSV,
        CSV_FIELDS,
        {
            "timestamp": now_iso,
            "content_hash": content_hash,
            "kev_total_catalog": kev_total,
            "latest_kev_cve": latest_cve,
            "gh_advisories_count": len(gh_items),
            "latest_ghsa_id": latest_ghsa,
        },
    )

    print(
        f"UPDATED: Security advisories — KEV total: {kev_total} "
        f"(latest: {latest_cve or latest_ghsa})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
