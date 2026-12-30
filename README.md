# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-30 19:00 UTC` · **Days Tracked:** `10` · **Total Snapshots:** `69`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-30 19:00 UTC` | Avg score `315.0` · `2309` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-29 22:00 UTC` | `40` repos · top `34347★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-29 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-29 22:00 UTC` | `1874` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-30](digests/2026-12-30.md) · [2026-12-29](digests/2026-12-29.md) · [2026-12-28](digests/2026-12-28.md) · [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md) · [2026-12-25](digests/2026-12-25.md) · [2026-12-24](digests/2026-12-24.md)

## Current Highlights

### Top Hacker News Stories

- [Ladybird is now available for Windows](https://ladybird.org/posts/windows-alpha/) — **468 pts**, 192 comments ([HN](https://news.ycombinator.com/item?id=51120999))
- [How LLMs work, an intuitive and visual guide](https://www.jonathanlhuang.com/llms/) — **293 pts**, 44 comments ([HN](https://news.ycombinator.com/item?id=51120884))
- [Embracing USB-C](https://chuck.is/usb-c/) — **143 pts**, 65 comments ([HN](https://news.ycombinator.com/item?id=51121362))
- [Ask HN: Is requiring Full Disk Access for a coding test normal now?](https://news.ycombinator.com/item?id=51090202) — **947 pts**, 653 comments ([HN](https://news.ycombinator.com/item?id=51090202))
- [Shrooms.md – recreational drugs for your agent](https://github.com/xraymemory/shrooms.md) — **126 pts**, 45 comments ([HN](https://news.ycombinator.com/item?id=51120843))

### Rising GitHub Repositories

- **AI & ML:** [PycKamil/skyfall](https://github.com/PycKamil/skyfall) (3305★, `Swift`) — A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [antonaraujo28/gap](https://github.com/antonaraujo28/gap) (514★, `Rust`) — For developers comparing package versions, Gap is a Windows tool that diffs two releases…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (34347★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.AI` [Reelvolve: Recursively Self-Evolving Code-Video Agents](http://arxiv.org/abs/2612.45391v1) ([PDF](https://arxiv.org/pdf/2612.45391v1.pdf)) — 2026-12-28
- `cs.RO` [Look Ahead Together, Act Locally: Learning a Shared Predictive Brain for Multi-Robot Manipulat…](http://arxiv.org/abs/2612.45387v1) ([PDF](https://arxiv.org/pdf/2612.45387v1.pdf)) — 2026-12-28
- `cs.CL` [LexA: Scaling Language Model Adaptation Beyond GPU Memory](http://arxiv.org/abs/2612.45385v1) ([PDF](https://arxiv.org/pdf/2612.45385v1.pdf)) — 2026-12-28
- `cs.CL` [Beyond Benchmark Scores: A Paired Audit of Acceptance and Correctness After Fine-Tuning Small…](http://arxiv.org/abs/2612.45380v1) ([PDF](https://arxiv.org/pdf/2612.45380v1.pdf)) — 2026-12-28
- `cs.LG` [RL Can Be Unscrambled: LLM Checkpoints Show What Was Really Rewarded](http://arxiv.org/abs/2612.45376v1) ([PDF](https://arxiv.org/pdf/2612.45376v1.pdf)) — 2026-12-28

### Latest Exploited Vulnerabilities (CISA KEV)

- **[CVE-2026-161211](https://nvd.nist.gov/vuln/detail/CVE-2026-161211)** (2026-12-29) — Validator Nu.Validator: Validator Nu.Validator Improper Control of Generation of Code Vulnerability
- **[CVE-2026-52728](https://nvd.nist.gov/vuln/detail/CVE-2026-52728)** (2026-12-29) — pluginsGLPI GenericObject: pluginsGLPI GenericObject Improper Control of Generation of Code Vulnerability
- **[CVE-2020-15175](https://nvd.nist.gov/vuln/detail/CVE-2020-15175)** (2026-12-29) — GLPI Project / Teclib GLPI: Teclib GLPI Files or Directories Accessible to External Parties Vulnerability
- **[CVE-2026-149358](https://nvd.nist.gov/vuln/detail/CVE-2026-149358)** (2026-12-29) — CAREL boss Supervisors: CAREL boss Supervisors Use of Weak Credentials Vulnerability
- **[CVE-2026-152654](https://nvd.nist.gov/vuln/detail/CVE-2026-152654)** (2026-12-28) — SonicWall SMA1000 Appliances: SonicWall SMA1000 Appliances Authentication Bypass Using an Alternate Path or Channe…

---

## How It Works

- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.
- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).
- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.
- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.
