# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-27 22:00 UTC` · **Days Tracked:** `7` · **Total Snapshots:** `53`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-27 19:00 UTC` | Avg score `217.8` · `1191` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-27 14:00 UTC` | `40` repos · top `33697★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-26 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-24 02:00 UTC` | `1867` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md) · [2026-12-25](digests/2026-12-25.md) · [2026-12-24](digests/2026-12-24.md) · [2026-12-23](digests/2026-12-23.md) · [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [JSON Huang: an algorithm for parsing JSON on GPUs](http://chunkofcoal.com/posts/gpu-json/) — **188 pts**, 47 comments ([HN](https://news.ycombinator.com/item?id=51075712))
- [Pulling Up the Ladder, Locking Down the Future](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) — **299 pts**, 130 comments ([HN](https://news.ycombinator.com/item?id=51074546))
- [Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023](https://epoch.ai/data-insights/nvidia-euv-capacity-share) — **245 pts**, 171 comments ([HN](https://news.ycombinator.com/item?id=51073598))
- [New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595) — **425 pts**, 142 comments ([HN](https://news.ycombinator.com/item?id=51072633))
- [Tinyapps.org: catalog of <1.44MB software for Windows and Mac](https://tinyapps.org/) — **217 pts**, 29 comments ([HN](https://news.ycombinator.com/item?id=51073734))

### Rising GitHub Repositories

- **AI & ML:** [xuliang2024/lowb](https://github.com/xuliang2024/lowb) (1263★, `TypeScript`) — AI 订阅卡网比价、自助小店行情与 API 中转站监控雷达（lowb.cc）：聚合 1,400+ 卡网/发卡站 39,500+ 商品报价，对比 ChatGPT Plus/Pro、…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [antonaraujo28/gap](https://github.com/antonaraujo28/gap) (514★, `Rust`) — For developers comparing package versions, Gap is a Windows tool that diffs two releases…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (33697★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.CV` [WorldShop: Training-Free Scene Editing for Interactive World Models](http://arxiv.org/abs/2612.41455v1) ([PDF](https://arxiv.org/pdf/2612.41455v1.pdf)) — 2026-12-24
- `cs.RO` [WAM Beats VLA on Most Tasks in a Controlled Comparison](http://arxiv.org/abs/2612.41454v1) ([PDF](https://arxiv.org/pdf/2612.41454v1.pdf)) — 2026-12-24
- `cs.CL` [RSIBench: Can AI Agents Improve Their Own Harnesses?](http://arxiv.org/abs/2612.41450v1) ([PDF](https://arxiv.org/pdf/2612.41450v1.pdf)) — 2026-12-24
- `cs.CV` [Strongly Language-Centric Causal World Models](http://arxiv.org/abs/2612.41447v1) ([PDF](https://arxiv.org/pdf/2612.41447v1.pdf)) — 2026-12-24
- `cs.RO` [RUA-R1: Scaling Reinforcement Learning across Heterogeneous Simulators for Robot-Use Agents](http://arxiv.org/abs/2612.41437v1) ([PDF](https://arxiv.org/pdf/2612.41437v1.pdf)) — 2026-12-24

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
