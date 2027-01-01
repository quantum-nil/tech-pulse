# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2027-01-01 07:00 UTC` · **Days Tracked:** `12` · **Total Snapshots:** `80`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2027-01-01 03:00 UTC` | Avg score `242.1` · `2106` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-31 22:00 UTC` | `40` repos · top `14206★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-31 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-31 22:00 UTC` | `1883` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2027-01-01](digests/2027-01-01.md) · [2026-12-31](digests/2026-12-31.md) · [2026-12-30](digests/2026-12-30.md) · [2026-12-29](digests/2026-12-29.md) · [2026-12-28](digests/2026-12-28.md) · [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md)

## Current Highlights

### Top Hacker News Stories

- [Chat titles and location data erroneously shared with fraud prevention provider](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider) — **53 pts**, 17 comments ([HN](https://news.ycombinator.com/item?id=51141937))
- [River-1-Base: 2.66T-parameter open-weight model](https://river.ai/river-1-base) — **657 pts**, 161 comments ([HN](https://news.ycombinator.com/item?id=51136885))
- [Three low-cost models scored above Claude Opus 5.5 on 28 coding tasks](https://pathguided.com/reports/workhorses) — **36 pts**, 3 comments ([HN](https://news.ycombinator.com/item?id=51141956))
- [Claude Sift Beacon Evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence) — **718 pts**, 545 comments ([HN](https://news.ycombinator.com/item?id=51134890))
- [The $25B Eigenvector [pdf]](https://www.rose-hulman.edu/~bryan/googleFinalVersionFixed.pdf) — **61 pts**, 22 comments ([HN](https://news.ycombinator.com/item?id=51140829))

### Rising GitHub Repositories

- **AI & ML:** [PycKamil/skyfall](https://github.com/PycKamil/skyfall) (3434★, `Swift`) — A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [antonaraujo28/gap](https://github.com/antonaraujo28/gap) (514★, `Rust`) — For developers comparing package versions, Gap is a Windows tool that diffs two releases…
- **Systems & Cloud:** [fursonek/smooth](https://github.com/fursonek/smooth) (14206★, `Rust`) — A bar, home panel, Start and window switcher for Windows 11, written in Rust

### Latest arXiv Preprints

- `cs.CR` [Simplicity: A Filtered LFSR Stream Cipher for Hybrid Homomorphic Encryption](http://arxiv.org/abs/2612.49159v1) ([PDF](https://arxiv.org/pdf/2612.49159v1.pdf)) — 2026-12-30
- `cs.RO` [AnthroVLA: Towards Human-Like Whole-Body Intelligence](http://arxiv.org/abs/2612.49157v1) ([PDF](https://arxiv.org/pdf/2612.49157v1.pdf)) — 2026-12-30
- `q-bio.NC` [In-context calibration enables universal motor decoding across individuals, tasks and species](http://arxiv.org/abs/2612.49156v1) ([PDF](https://arxiv.org/pdf/2612.49156v1.pdf)) — 2026-12-30
- `cs.HC` [Threat Protection Configuration for AI-Assisted Programming](http://arxiv.org/abs/2612.49152v1) ([PDF](https://arxiv.org/pdf/2612.49152v1.pdf)) — 2026-12-30
- `cs.CV` [Weight-Space 3D Object Localization on Real-World NeRFs](http://arxiv.org/abs/2612.49149v1) ([PDF](https://arxiv.org/pdf/2612.49149v1.pdf)) — 2026-12-30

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
