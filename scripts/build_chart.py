"""Generate a clean, dependency-free SVG summary card of cross-feed keyword trends."""

from __future__ import annotations

import html
import sys
from pathlib import Path

if __package__ is None or __package__ == "":
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.utils import DATA_DIR, load_json, write_text

SUMMARY_JSON = DATA_DIR / "stats" / "summary.json"
OUT_SVG = DATA_DIR / "stats" / "trend_chart.svg"

BAR_COLORS = [
    "#38bdf8",
    "#818cf8",
    "#34d399",
    "#fbbf24",
    "#fb7185",
    "#a78bfa",
    "#2dd4bf",
    "#f97316",
]


def _render_svg(summary: dict) -> str:
    keywords: dict[str, int] = summary.get("top_keywords") or {}
    items = list(keywords.items())[:8]
    metrics = summary.get("latest_metrics") or {}
    updated = html.escape(summary.get("updated_label", ""))

    width = 820
    height = 330
    left_pad = 150
    right_pad = 60
    bar_area = width - left_pad - right_pad
    max_val = max((v for _, v in items), default=1) or 1

    bars_svg: list[str] = []
    start_y = 104
    row_h = 26

    if not items:
        bars_svg.append(
            '<text x="410" y="190" fill="#94a3b8" font-size="14" text-anchor="middle">'
            "No keyword trend data collected yet."
            "</text>"
        )
    else:
        for idx, (kw, count) in enumerate(items):
            y = start_y + idx * row_h
            bar_w = max(14, int((count / max_val) * bar_area))
            color = BAR_COLORS[idx % len(BAR_COLORS)]
            label = html.escape(kw)
            bars_svg.append(
                f'<text x="{left_pad - 12}" y="{y + 13}" fill="#e2e8f0" font-size="12" '
                f'font-weight="600" text-anchor="end">{label}</text>'
            )
            bars_svg.append(
                f'<rect x="{left_pad}" y="{y + 2}" width="{bar_area}" height="15" rx="4" fill="#1e293b"/>'
            )
            bars_svg.append(
                f'<rect x="{left_pad}" y="{y + 2}" width="{bar_w}" height="15" rx="4" fill="{color}"/>'
            )
            bars_svg.append(
                f'<text x="{left_pad + bar_w + 8}" y="{y + 13}" fill="#cbd5e1" '
                f'font-size="11" font-weight="600">{count}</text>'
            )

    cards = [
        ("HN Avg Score", str(metrics.get("hn_avg_score", 0)), "#38bdf8"),
        ("Repos Tracked", str(metrics.get("gh_repos_tracked", 0)), "#34d399"),
        ("arXiv Papers", str(metrics.get("arxiv_papers", 0)), "#818cf8"),
        ("CISA KEV CVEs", str(metrics.get("kev_total", 0)), "#fb7185"),
    ]
    cards_svg: list[str] = []
    card_w = 182
    gap = 14
    card_start_x = 25
    for idx, (title, value, accent) in enumerate(cards):
        cx = card_start_x + idx * (card_w + gap)
        cards_svg.append(
            f'<rect x="{cx}" y="44" width="{card_w}" height="46" rx="8" fill="#1e293b" stroke="#334155" stroke-width="1"/>'
        )
        cards_svg.append(
            f'<rect x="{cx}" y="44" width="4" height="46" rx="2" fill="{accent}"/>'
        )
        cards_svg.append(
            f'<text x="{cx + 14}" y="62" fill="#94a3b8" font-size="10" font-weight="600">{title.upper()}</text>'
        )
        cards_svg.append(
            f'<text x="{cx + 14}" y="81" fill="#f8fafc" font-size="16" font-weight="700">{html.escape(value)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Tech and AI Pulse Trend Dashboard">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#111827"/>
    </linearGradient>
  </defs>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
  </style>
  <rect width="{width}" height="{height}" rx="12" fill="url(#bg)" stroke="#334155" stroke-width="1"/>
  <text x="25" y="28" fill="#f8fafc" font-size="16" font-weight="700">Tech &amp; AI Pulse — Cross-Feed Keyword Trends</text>
  <text x="{width - 25}" y="28" fill="#94a3b8" font-size="11" text-anchor="end">Updated: {updated}</text>
  {"".join(cards_svg)}
  {"".join(bars_svg)}
  <text x="25" y="{height - 12}" fill="#64748b" font-size="10">Sources: Hacker News · GitHub Search API · arXiv · CISA KEV &amp; GitHub Advisories</text>
  <text x="{width - 25}" y="{height - 12}" fill="#64748b" font-size="10" text-anchor="end">Snapshots collected: {summary.get('total_snapshots', 0)}</text>
</svg>
"""


def main() -> int:
    summary = load_json(SUMMARY_JSON, {}) or {}
    svg = _render_svg(summary)
    write_text(OUT_SVG, svg)
    print("UPDATED: Generated data/stats/trend_chart.svg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
