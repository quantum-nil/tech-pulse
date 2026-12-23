# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-23 23:00 UTC` · **Days Tracked:** `3` · **Total Snapshots:** `23`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-23 21:00 UTC` | Avg score `140.1` · `607` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-23 16:00 UTC` | `40` repos · top `28870★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-23 08:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-23 02:00 UTC` | `1863` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-23](digests/2026-12-23.md) · [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [Shellvetica](https://eieio.games/shellvetica/) — **717 pts**, 110 comments ([HN](https://news.ycombinator.com/item?id=51025885))
- [Show HN: Tracking HN sentiment on AI labs and their models](https://www.adriankrebs.ch/hn-lab-sentiment/) — **247 pts**, 118 comments ([HN](https://news.ycombinator.com/item?id=51026332))
- [We are entering the software singularity](https://borischerny.com/ai/2026/12/21/software-singularity.html) — **53 pts**, 41 comments ([HN](https://news.ycombinator.com/item?id=50999769))
- [Reverse-engineering a tiny 1980s chip that plays Christmas tunes (2021)](http://www.righto.com/2021/12/reverse-engineering-tiny-1980s-chip.html) — **73 pts**, 14 comments ([HN](https://news.ycombinator.com/item?id=51028154))
- [Beating optimized CUDA with ordinary Rust](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/) — **239 pts**, 97 comments ([HN](https://news.ycombinator.com/item?id=51025260))

### Rising GitHub Repositories

- **AI & ML:** [xuliang2024/lowb](https://github.com/xuliang2024/lowb) (1071★, `TypeScript`) — AI 订阅卡网比价、自助小店行情与 API 中转站监控雷达（lowb.cc）：聚合 1,400+ 卡网/发卡站 39,500+ 商品报价，对比 ChatGPT Plus/Pro、…
- **Developer Tools:** [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (8424★, `Python`) — Your own uncensored AI on your computer or phone. One command checks your device, picks t…
- **Security & Privacy:** [Exploit-Garbage/Plumb](https://github.com/Exploit-Garbage/Plumb) (890★, `Python`) — Autonomous multi-agent 0-day vulnerability research system for closed-source, self-hosted…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (28870★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.LG` [Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE](http://arxiv.org/abs/2612.37744v1) ([PDF](https://arxiv.org/pdf/2612.37744v1.pdf)) — 2026-12-22
- `quant-ph` [Fast Quantum Algorithms for Collision Finding Require Exponential Memory](http://arxiv.org/abs/2612.37740v1) ([PDF](https://arxiv.org/pdf/2612.37740v1.pdf)) — 2026-12-22
- `cs.CV` [Demographic Bias in Text-to-Image Generation: A Cross-Model Assessment of Occupational Stereot…](http://arxiv.org/abs/2612.37735v1) ([PDF](https://arxiv.org/pdf/2612.37735v1.pdf)) — 2026-12-22
- `cs.PL` [FARM: Cost-Effective Compiler Bug Detection via Agentic Reasoning and CPU Co-Allocation](http://arxiv.org/abs/2612.37731v1) ([PDF](https://arxiv.org/pdf/2612.37731v1.pdf)) — 2026-12-22
- `cs.AI` [Is Holm Correction the New "Delve"? Tracing AI Influence on Research Design in ICLR Submissions](http://arxiv.org/abs/2612.37726v1) ([PDF](https://arxiv.org/pdf/2612.37726v1.pdf)) — 2026-12-22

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
