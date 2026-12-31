# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-31 20:00 UTC` · **Days Tracked:** `11` · **Total Snapshots:** `76`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-31 16:00 UTC` | Avg score `164.3` · `1000` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-31 16:00 UTC` | `40` repos · top `34347★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-31 16:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-29 22:00 UTC` | `1874` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-31](digests/2026-12-31.md) · [2026-12-30](digests/2026-12-30.md) · [2026-12-29](digests/2026-12-29.md) · [2026-12-28](digests/2026-12-28.md) · [2026-12-27](digests/2026-12-27.md) · [2026-12-26](digests/2026-12-26.md) · [2026-12-25](digests/2026-12-25.md)

## Current Highlights

### Top Hacker News Stories

- [ChatGPT Desktop uploads local code with training and analytics off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) — **311 pts**, 117 comments ([HN](https://news.ycombinator.com/item?id=51133672))
- [Claude Sift Beacon Evidence](https://github.com/DavidBellamy/claude-sift-beacon-evidence) — **985 pts**, 374 comments ([HN](https://news.ycombinator.com/item?id=51130170))
- ["Good Enough" Local Inference on Mac](https://wwws.nightwatchcybersecurity.com/2026/12/31/good-enough-local-inference-on-mac/) — **74 pts**, 40 comments ([HN](https://news.ycombinator.com/item?id=51132881))
- [Niri 26.12 Released](https://lwn.net/Articles/1117144/) — **35 pts**, 11 comments ([HN](https://news.ycombinator.com/item?id=51133629))
- [Performance Prompts](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) — **128 pts**, 24 comments ([HN](https://news.ycombinator.com/item?id=51131787))

### Rising GitHub Repositories

- **AI & ML:** [PycKamil/skyfall](https://github.com/PycKamil/skyfall) (3434★, `Swift`) — A local-first macOS computer-use agent powered by Gemma and Apple Core AI. It understands…
- **Developer Tools:** [rustyardorg/rustyard](https://github.com/rustyardorg/rustyard) (1679★, `Rust`) — Free, open-source app store and package manager for Rust apps. Includes an MCP server for…
- **Security & Privacy:** [antonaraujo28/gap](https://github.com/antonaraujo28/gap) (514★, `Rust`) — For developers comparing package versions, Gap is a Windows tool that diffs two releases…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (34347★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.CR` [Simplicity: A Filtered LFSR Stream Cipher for Hybrid Homomorphic Encryption](http://arxiv.org/abs/2612.49159v1) ([PDF](https://arxiv.org/pdf/2612.49159v1.pdf)) — 2026-12-30
- `cs.RO` [AnthroVLA: Towards Human-Like Whole-Body Intelligence](http://arxiv.org/abs/2612.49157v1) ([PDF](https://arxiv.org/pdf/2612.49157v1.pdf)) — 2026-12-30
- `q-bio.NC` [In-context calibration enables universal motor decoding across individuals, tasks and species](http://arxiv.org/abs/2612.49156v1) ([PDF](https://arxiv.org/pdf/2612.49156v1.pdf)) — 2026-12-30
- `cs.HC` [Threat Protection Configuration for AI-Assisted Programming](http://arxiv.org/abs/2612.49152v1) ([PDF](https://arxiv.org/pdf/2612.49152v1.pdf)) — 2026-12-30
- `cs.CV` [Weight-Space 3D Object Localization on Real-World NeRFs](http://arxiv.org/abs/2612.49149v1) ([PDF](https://arxiv.org/pdf/2612.49149v1.pdf)) — 2026-12-30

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
