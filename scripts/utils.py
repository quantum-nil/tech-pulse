"""Shared stdlib-only helpers for HTTP, hashing, JSON, CSV, and Markdown."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
FEEDS_DIR = ROOT_DIR / "feeds"
DIGESTS_DIR = ROOT_DIR / "digests"
CONFIG_PATH = ROOT_DIR / "config.json"

USER_AGENT = "tech-pulse-bot/1.0 (https://github.com; automated open-source research aggregator)"


def load_config() -> dict[str, Any]:
    with CONFIG_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def utc_iso() -> str:
    return utc_now().strftime("%Y-%m-%dT%H:%M:%SZ")


def utc_date() -> str:
    return utc_now().strftime("%Y-%m-%d")


def utc_hour_label() -> str:
    return utc_now().strftime("%Y-%m-%d %H:00 UTC")


def fetch_url(
    url: str,
    headers: dict[str, str] | None = None,
    timeout: int = 25,
) -> bytes:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "*/*"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_json(
    url: str,
    headers: dict[str, str] | None = None,
    timeout: int = 25,
) -> Any:
    hdrs = {"Accept": "application/json"}
    if headers:
        hdrs.update(headers)
    raw = fetch_url(url, headers=hdrs, timeout=timeout)
    return json.loads(raw.decode("utf-8"))


def compute_content_hash(payload: Any) -> str:
    """Stable SHA-256 hash of meaningful content (ignores volatile timestamps)."""
    serialized = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:16]


def load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def append_csv_row(path: Path, fieldnames: list[str], row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = path.exists() and path.stat().st_size > 0
    with path.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({k: row.get(k, "") for k in fieldnames})


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def md_escape(text: str | None) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"\s+", " ", str(text)).strip()
    return cleaned.replace("|", "\\|")


def truncate(text: str | None, max_len: int = 120) -> str:
    if not text:
        return ""
    cleaned = re.sub(r"\s+", " ", str(text)).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 1].rstrip() + "…"


def github_headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def extract_domain(url: str | None) -> str:
    if not url:
        return "news.ycombinator.com"
    try:
        parsed = urllib.parse.urlparse(url)
        host = parsed.netloc.lower()
        if host.startswith("www."):
            host = host[4:]
        return host or "news.ycombinator.com"
    except Exception:
        return ""


def count_keyword_hits(texts: list[str], keywords: list[str]) -> dict[str, int]:
    joined = "\n".join(texts).lower()
    hits: dict[str, int] = {}
    for kw in keywords:
        pattern = r"\b" + re.escape(kw.lower()) + r"\b"
        count = len(re.findall(pattern, joined))
        if count > 0:
            hits[kw] = count
    return dict(sorted(hits.items(), key=lambda x: (-x[1], x[0].lower())))
