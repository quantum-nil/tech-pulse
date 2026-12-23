# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-23 06:00 UTC` · **Days Tracked:** `3` · **Total Snapshots:** `17`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-23 02:00 UTC` | Avg score `353.6` · `2125` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-23 02:00 UTC` | `40` repos · top `28870★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-22 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-23 02:00 UTC` | `1863` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-23](digests/2026-12-23.md) · [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [Starship Caught](https://www.space.com/news/live/spacex-starship-flight-16-live-updates-december-22-2026-starship-launch-double-landing-attempt) — **1028 pts**, 573 comments ([HN](https://news.ycombinator.com/item?id=51012156))
- [Tell HN: Upvote interesting stories on /newest](https://news.ycombinator.com/item?id=51008888) — **487 pts**, 56 comments ([HN](https://news.ycombinator.com/item?id=51008888))
- [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) — **1304 pts**, 262 comments ([HN](https://news.ycombinator.com/item?id=51008586))
- [OpenRouter Introduces "Verified ZDR"](https://openrouter.ai/blog/announcements/verified-zdr/) — **342 pts**, 156 comments ([HN](https://news.ycombinator.com/item?id=51012951))
- [Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411) — **114 pts**, 10 comments ([HN](https://news.ycombinator.com/item?id=51016411))

### Rising GitHub Repositories

- **AI & ML:** [xuliang2024/lowb](https://github.com/xuliang2024/lowb) (1007★, `TypeScript`) — AI 订阅卡网比价、自助小店行情与 API 中转站监控雷达（lowb.cc）：聚合 1,400+ 卡网/发卡站 39,500+ 商品报价，对比 ChatGPT Plus/Pro、…
- **Developer Tools:** [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (8424★, `Python`) — Your own uncensored AI on your computer or phone. One command checks your device, picks t…
- **Security & Privacy:** [Exploit-Garbage/Plumb](https://github.com/Exploit-Garbage/Plumb) (890★, `Python`) — Autonomous multi-agent 0-day vulnerability research system for closed-source, self-hosted…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (28870★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.CV` [Atlas: Persistent Spatial Memory for Map-Grounded World Generation](http://arxiv.org/abs/2612.35528v1) ([PDF](https://arxiv.org/pdf/2612.35528v1.pdf)) — 2026-12-21
- `cs.CL` [StrideKV: Accelerating Batched Long-Context Decoding via Periodic Reuse of Retrieved KV Cache](http://arxiv.org/abs/2612.35527v1) ([PDF](https://arxiv.org/pdf/2612.35527v1.pdf)) — 2026-12-21
- `cs.LG` [OmegaLoop: Towards Scalable Deep Looping in Language Models](http://arxiv.org/abs/2612.35519v1) ([PDF](https://arxiv.org/pdf/2612.35519v1.pdf)) — 2026-12-21
- `cs.CL` [Signals and Limits of Black-Box Text Watermark Detection](http://arxiv.org/abs/2612.35509v1) ([PDF](https://arxiv.org/pdf/2612.35509v1.pdf)) — 2026-12-21
- `cs.LG` [Graph2Rule: Learning Behavioral Rules from Transformer Computation Graphs](http://arxiv.org/abs/2612.35501v1) ([PDF](https://arxiv.org/pdf/2612.35501v1.pdf)) — 2026-12-21

### Latest Exploited Vulnerabilities (CISA KEV)

- **[CVE-2026-138442](https://nvd.nist.gov/vuln/detail/CVE-2026-138442)** (2026-12-22) — ServiceNow ServiceNow AI Platform: ServiceNow AI Platform Unsafe Reflection Vulnerability
- **[CVE-2026-145459](https://nvd.nist.gov/vuln/detail/CVE-2026-145459)** (2026-12-22) — Apple iOS and iPadOS: Apple iOS and iPadOS SQL Injection Vulnerability
- **[CVE-2026-152070](https://nvd.nist.gov/vuln/detail/CVE-2026-152070)** (2026-12-18) — Acronis Acronis Backup: Acronis Backup Improper Authorization Vulnerability
- **[CVE-2026-152079](https://nvd.nist.gov/vuln/detail/CVE-2026-152079)** (2026-12-18) — Acronis Acronis Backup: Acronis Backup OS Command Injection Vulnerability
- **[CVE-2026-146888](https://nvd.nist.gov/vuln/detail/CVE-2026-146888)** (2026-12-18) — Mitel MiCollab: Mitel MiCollab OS Command Injection Vulnerability

---

## How It Works

- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.
- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).
- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.
- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.
