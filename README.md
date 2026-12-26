# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-26 06:00 UTC` · **Days Tracked:** `6` · **Total Snapshots:** `40`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-26 02:00 UTC` | Avg score `178.7` · `1273` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-26 02:00 UTC` | `40` repos · top `33244★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-23 08:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-24 02:00 UTC` | `1867` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-26](digests/2026-12-26.md) · [2026-12-25](digests/2026-12-25.md) · [2026-12-24](digests/2026-12-24.md) · [2026-12-23](digests/2026-12-23.md) · [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [Freenet 1.0](https://freenet.org/about/news/freenet-1-0/) — **779 pts**, 270 comments ([HN](https://news.ycombinator.com/item?id=51052051))
- [Claude Opus 5.6 takes the #1 spot on the Artificial Analysis Intelligence Index](https://artificialanalysis.ai/articles/claude-opus-5-6-and-sonnet-5-6) — **22 pts**, 21 comments ([HN](https://news.ycombinator.com/item?id=51056347))
- [Dolphin Progress Release 2612](https://dolphin-emu.org/blog/2026/12/25/dolphin-progress-report-release-2612/) — **47 pts**, 9 comments ([HN](https://news.ycombinator.com/item?id=51055724))
- [Ask HN: What fiction books have you been reading in 2026?](https://news.ycombinator.com/item?id=51053147) — **185 pts**, 365 comments ([HN](https://news.ycombinator.com/item?id=51053147))
- [Evil Attractor States in LLMs](https://www.lesswrong.com/posts/Ya4d5kYsj4Epxo4W9/evil-attractor-states-in-llms) — **84 pts**, 46 comments ([HN](https://news.ycombinator.com/item?id=51054983))

### Rising GitHub Repositories

- **AI & ML:** [xuliang2024/lowb](https://github.com/xuliang2024/lowb) (1071★, `TypeScript`) — AI 订阅卡网比价、自助小店行情与 API 中转站监控雷达（lowb.cc）：聚合 1,400+ 卡网/发卡站 39,500+ 商品报价，对比 ChatGPT Plus/Pro、…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [Exploit-Garbage/Plumb](https://github.com/Exploit-Garbage/Plumb) (890★, `Python`) — Autonomous multi-agent 0-day vulnerability research system for closed-source, self-hosted…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (33244★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.LG` [Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE](http://arxiv.org/abs/2612.37744v1) ([PDF](https://arxiv.org/pdf/2612.37744v1.pdf)) — 2026-12-22
- `quant-ph` [Fast Quantum Algorithms for Collision Finding Require Exponential Memory](http://arxiv.org/abs/2612.37740v1) ([PDF](https://arxiv.org/pdf/2612.37740v1.pdf)) — 2026-12-22
- `cs.CV` [Demographic Bias in Text-to-Image Generation: A Cross-Model Assessment of Occupational Stereot…](http://arxiv.org/abs/2612.37735v1) ([PDF](https://arxiv.org/pdf/2612.37735v1.pdf)) — 2026-12-22
- `cs.PL` [FARM: Cost-Effective Compiler Bug Detection via Agentic Reasoning and CPU Co-Allocation](http://arxiv.org/abs/2612.37731v1) ([PDF](https://arxiv.org/pdf/2612.37731v1.pdf)) — 2026-12-22
- `cs.AI` [Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions](http://arxiv.org/abs/2612.37726v1) ([PDF](https://arxiv.org/pdf/2612.37726v1.pdf)) — 2026-12-22

### Latest Exploited Vulnerabilities (CISA KEV)

- **[CVE-2026-156442](https://nvd.nist.gov/vuln/detail/CVE-2026-156442)** (2026-12-23) — Quantum CatDV: Quantum CatDV Server Improper Neutralization of Special Elements used in an SQL Comm…
- **[CVE-2026-156441](https://nvd.nist.gov/vuln/detail/CVE-2026-156441)** (2026-12-23) — Quantum CatDV: Quantum CatDV Server Missing Authentication for Critical Function Vulnerability
- **[CVE-2026-125615](https://nvd.nist.gov/vuln/detail/CVE-2026-125615)** (2026-12-23) — Six Apart Movable Type: Six Apart Movable Type OS Command Injection Vulnerability
- **[CVE-2026-144980](https://nvd.nist.gov/vuln/detail/CVE-2026-144980)** (2026-12-23) — Six Apart Movable Type: Six Apart Movable Type Observable Discrepancy Vulnerability
- **[CVE-2026-138442](https://nvd.nist.gov/vuln/detail/CVE-2026-138442)** (2026-12-22) — ServiceNow ServiceNow AI Platform: ServiceNow AI Platform Unsafe Reflection Vulnerability

---

## How It Works

- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.
- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).
- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.
- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.
