# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2027-01-01 20:00 UTC` · **Days Tracked:** `12` · **Total Snapshots:** `83`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2027-01-01 12:00 UTC` | Avg score `275.4` · `1505` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2027-01-01 12:00 UTC` | `40` repos · top `14206★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2027-01-01 12:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-31 22:00 UTC` | `1883` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2027-01-01](digests/2027-01-01.md) · [2026-12-31](digests/2026-12-31.md) · [2026-12-30](digests/2026-12-30.md) · [2026-12-29](digests/2026-12-29.md) · [2026-12-28](digests/2026-12-28.md) · [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md)

## Current Highlights

### Top Hacker News Stories

- [Codex Desktop sends raw Git diffs to analytics with analytics disabled](https://github.com/openai/codex/issues/71902) — **498 pts**, 128 comments ([HN](https://news.ycombinator.com/item?id=51143884))
- [The Last Shelf – A Project to Decentralize Anna's Archive](https://thelastshelf.org/) — **660 pts**, 132 comments ([HN](https://news.ycombinator.com/item?id=51137492))
- [Dow dumped record amount of likely cancer-causing toxin into Mississippi River](https://floodlightnews.org/dow-dioxane-mississippi-river-louisiana/) — **243 pts**, 73 comments ([HN](https://news.ycombinator.com/item?id=51143406))
- [A toy phone sold on Amazon had a hidden program in it to check in and send texts](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home) — **102 pts**, 30 comments ([HN](https://news.ycombinator.com/item?id=51144190))
- [River-1-Base: 2.66T-parameter open-weight model](https://river.ai/river-1-base) — **898 pts**, 225 comments ([HN](https://news.ycombinator.com/item?id=51136885))

### Rising GitHub Repositories

- **AI & ML:** [PycKamil/skyfall](https://github.com/PycKamil/skyfall) (3434★, `Swift`) — A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [Moreiramarilyn/cursor-rules](https://github.com/Moreiramarilyn/cursor-rules) (642★, `Rust`) — For developers using AI coding agents, Cursor Rules is the rules file collection that enc…
- **Systems & Cloud:** [fursonek/smooth](https://github.com/fursonek/smooth) (14206★, `Rust`) — A bar, home panel, Start and window switcher for Windows 11, written in Rust

### Latest arXiv Preprints

- `cs.AI` [Silent Influence: How Minimal Inter-Agent Context Shapes LLM Behavior](http://arxiv.org/abs/2612.51184v1) ([PDF](https://arxiv.org/pdf/2612.51184v1.pdf)) — 2026-12-31
- `stat.ML` [High-dimensional Bayesian Inversion with Black-box Simulators](http://arxiv.org/abs/2612.51164v1) ([PDF](https://arxiv.org/pdf/2612.51164v1.pdf)) — 2026-12-31
- `cs.SE` [Can We Catch Silent Handoff Failures in Agent Teams Before Code Exists? A Metamorphic Testing…](http://arxiv.org/abs/2612.51150v1) ([PDF](https://arxiv.org/pdf/2612.51150v1.pdf)) — 2026-12-31
- `cond-mat.str-el` [Supervised extrapolation of quantum many-body eigenstates with neural networks](http://arxiv.org/abs/2612.51148v1) ([PDF](https://arxiv.org/pdf/2612.51148v1.pdf)) — 2026-12-31
- `quant-ph` [A Zero-Sum Characterization of Conference Key Distillation from Stabilizer Codes](http://arxiv.org/abs/2612.51143v1) ([PDF](https://arxiv.org/pdf/2612.51143v1.pdf)) — 2026-12-31

### Latest Exploited Vulnerabilities (CISA KEV)

- **[CVE-2026-160777](https://nvd.nist.gov/vuln/detail/CVE-2026-160777)** (2026-12-31) — Halo Service Solutions HaloPSA: Halo Service Solutions HaloPSA Authentication Bypass Using an Alternate Path or Chan…
- **[CVE-2026-107105](https://nvd.nist.gov/vuln/detail/CVE-2026-107105)** (2026-12-30) — Trellix Trellix HX Console: Trellix HX Console Authentication Bypass Using an Alternate Path or Channel Vulnerab…
- **[CVE-2026-149566](https://nvd.nist.gov/vuln/detail/CVE-2026-149566)** (2026-12-30) — Broadcom VMware vCenter: Broadcom VMware vCenter OS Command Injection Vulnerability
- **[CVE-2026-13403](https://nvd.nist.gov/vuln/detail/CVE-2026-13403)** (2026-12-30) — Trellix Trellix HX Console: Trellix HX Console Server-Side Request Forgery Vulnerability
- **[CVE-2026-107101](https://nvd.nist.gov/vuln/detail/CVE-2026-107101)** (2026-12-30) — Trellix Trellix HX Console: Trellix HX Console Authentication Bypass by Spoofing Vulnerability

---

## How It Works

- **Zero external Python dependencies** — uses only the Python standard library for fast, reliable runs.
- **Change-detection hashing** — commits are created *only* when live feed content genuinely changes (never empty or fake commits).
- **Focused, granular commits** — each feed updates its own JSON snapshot, historical CSV, and Markdown report in a dedicated commit.
- **Setup Guide** — see [SETUP.md](SETUP.md) for configuring GitHub Actions and linking commits to your GitHub profile.
