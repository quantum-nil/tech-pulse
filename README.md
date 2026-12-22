# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-22 14:00 UTC` · **Days Tracked:** `2` · **Total Snapshots:** `10`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-22 08:00 UTC` | Avg score `480.5` · `2957` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-22 08:00 UTC` | `40` repos · top `28870★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-22 08:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-21 18:00 UTC` | `1861` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) — **394 pts**, 112 comments ([HN](https://news.ycombinator.com/item?id=51002442))
- ["I can't give you that tokenizer"](https://claude.ai/share/0d902ed2-54a7-4197-9558-4317fb8ca8b1) — **1879 pts**, 550 comments ([HN](https://news.ycombinator.com/item?id=50999227))
- [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) — **576 pts**, 221 comments ([HN](https://news.ycombinator.com/item?id=51000839))
- [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) — **138 pts**, 64 comments ([HN](https://news.ycombinator.com/item?id=51002896))
- [Kimi K3.2 Flash](https://www.kimi.ai/blog/kimi-k3-2-flash) — **528 pts**, 108 comments ([HN](https://news.ycombinator.com/item?id=51000756))

### Rising GitHub Repositories

- **AI & ML:** [xuliang2024/lowb](https://github.com/xuliang2024/lowb) (936★, `TypeScript`) — AI 订阅卡网比价、自助小店行情与 API 中转站监控雷达（lowb.cc）：聚合 1,400+ 卡网/发卡站 39,500+ 商品报价，对比 ChatGPT Plus/Pro、…
- **Developer Tools:** [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (8334★, `Python`) — Your own uncensored AI on your computer or phone. One command checks your device, picks t…
- **Security & Privacy:** [Exploit-Garbage/Plumb](https://github.com/Exploit-Garbage/Plumb) (890★, `Python`) — Autonomous multi-agent 0-day vulnerability research system for closed-source, self-hosted…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (28870★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.LG` [Anticipating Domain Shifts via Geometry-Guided Functional Probing](http://arxiv.org/abs/2612.35338v1) ([PDF](https://arxiv.org/pdf/2612.35338v1.pdf)) — 2026-12-21
- `cs.AI` [Verification Loops in Agentic Workflows: When They Help, When They Hurt, and Where to Place Th…](http://arxiv.org/abs/2612.35337v1) ([PDF](https://arxiv.org/pdf/2612.35337v1.pdf)) — 2026-12-21
- `cs.CL` [Meaning Changes: Creating French Corpora of Discourse Connectives and Relations across Genres](http://arxiv.org/abs/2612.35336v1) ([PDF](https://arxiv.org/pdf/2612.35336v1.pdf)) — 2026-12-21
- `cs.LG` [Language-Reasoning JEPA: A Latent World Model for Planning over Language](http://arxiv.org/abs/2612.35332v1) ([PDF](https://arxiv.org/pdf/2612.35332v1.pdf)) — 2026-12-21
- `cs.AI` [When Does the Prediction Goal Change the Next Intervention?](http://arxiv.org/abs/2612.35324v1) ([PDF](https://arxiv.org/pdf/2612.35324v1.pdf)) — 2026-12-21

### Latest Exploited Vulnerabilities (CISA KEV)

- **[CVE-2026-152070](https://nvd.nist.gov/vuln/detail/CVE-2026-152070)** (2026-12-18) — Acronis Acronis Backup: Acronis Backup Improper Authorization Vulnerability
- **[CVE-2026-152079](https://nvd.nist.gov/vuln/detail/CVE-2026-152079)** (2026-12-18) — Acronis Acronis Backup: Acronis Backup OS Command Injection Vulnerability
- **[CVE-2026-146888](https://nvd.nist.gov/vuln/detail/CVE-2026-146888)** (2026-12-18) — Mitel MiCollab: Mitel MiCollab OS Command Injection Vulnerability
- **[CVE-2026-146879](https://nvd.nist.gov/vuln/detail/CVE-2026-146879)** (2026-12-18) — Mitel MiCollab: Mitel MiCollab Use of Hard-coded Credentials Vulnerability
- **[CVE-2026-146868](https://nvd.nist.gov/vuln/detail/CVE-2026-146868)** (2026-12-18) — Mitel MiCollab and MiVoice: Mitel MiCollab and MiVoice Unrestricted Upload of File with Dangerous Type Vulnerabi…

---

## How It Works

- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.
- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).
- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.
- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.
