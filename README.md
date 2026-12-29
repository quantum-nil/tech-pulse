# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-29 20:00 UTC` · **Days Tracked:** `9` · **Total Snapshots:** `63`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-29 16:00 UTC` | Avg score `256.1` · `1827` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-29 16:00 UTC` | `40` repos · top `33697★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-29 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-24 02:00 UTC` | `1867` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-29](digests/2026-12-29.md) · [2026-12-28](digests/2026-12-28.md) · [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md) · [2026-12-25](digests/2026-12-25.md) · [2026-12-24](digests/2026-12-24.md) · [2026-12-23](digests/2026-12-23.md)

## Current Highlights

### Top Hacker News Stories

- [Google says attacker copied Gemini 4 Hydrogen and Carbon code](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) — **559 pts**, 309 comments ([HN](https://news.ycombinator.com/item?id=51104011))
- [Sony updates PlayStation privacy policy with AI rules users can't opt out of](https://www.notebookcheck.net/New-PlayStation-Privacy-Policy-lets-Sony-train-AI-on-personal-data-with-no-opt-out.1488073.0.html) — **440 pts**, 236 comments ([HN](https://news.ycombinator.com/item?id=51102198))
- [Marlin-4B, 2.6 GB model beating Mistral 24B and Gemma 12B at 115T/s](https://github.com/simeronAI/marlin) — **37 pts**, 4 comments ([HN](https://news.ycombinator.com/item?id=51105330))
- [Claimed Lean Proofs of Langlands Reciprocity, Grand Riemann, etc.](https://github.com/constantterm/gln/tree/main) — **138 pts**, 16 comments ([HN](https://news.ycombinator.com/item?id=51103319))
- [Show HN: Kanti TTS – 254KB CPU-Only, Open-Source Neural TTS Model](https://kantiai.com/) — **78 pts**, 31 comments ([HN](https://news.ycombinator.com/item?id=51104266))

### Rising GitHub Repositories

- **AI & ML:** [PycKamil/skyfall](https://github.com/PycKamil/skyfall) (3305★, `Swift`) — A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [antonaraujo28/gap](https://github.com/antonaraujo28/gap) (514★, `Rust`) — For developers comparing package versions, Gap is a Windows tool that diffs two releases…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (33697★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.AI` [Reelvolve: Recursively Self-Evolving Code-Video Agents](http://arxiv.org/abs/2612.45391v1) ([PDF](https://arxiv.org/pdf/2612.45391v1.pdf)) — 2026-12-28
- `cs.RO` [Look Ahead Together, Act Locally: Learning a Shared Predictive Brain for Multi-Robot Manipulat…](http://arxiv.org/abs/2612.45387v1) ([PDF](https://arxiv.org/pdf/2612.45387v1.pdf)) — 2026-12-28
- `cs.CL` [LexA: Scaling Language Model Adaptation Beyond GPU Memory](http://arxiv.org/abs/2612.45385v1) ([PDF](https://arxiv.org/pdf/2612.45385v1.pdf)) — 2026-12-28
- `cs.CL` [Beyond Benchmark Scores: A Paired Audit of Acceptance and Correctness After Fine-Tuning Small…](http://arxiv.org/abs/2612.45380v1) ([PDF](https://arxiv.org/pdf/2612.45380v1.pdf)) — 2026-12-28
- `cs.LG` [RL Can Be Unscrambled: LLM Checkpoints Show What Was Really Rewarded](http://arxiv.org/abs/2612.45376v1) ([PDF](https://arxiv.org/pdf/2612.45376v1.pdf)) — 2026-12-28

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
