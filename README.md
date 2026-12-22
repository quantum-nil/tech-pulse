# Tech & AI Pulse

An automated, zero-API-key **Tech, AI, Open-Source & Security Intelligence Hub** powered by GitHub Actions. It continuously aggregates, deduplicates, tracks historical time-series metrics, and publishes curated Markdown digests across four live public sources:

- **Hacker News** — Top, Show HN, and Ask HN stories (hourly)
- **GitHub Open-Source Radar** — Rising newly-created repositories in AI/ML, DevTools, Security, and Systems/Cloud
- **arXiv CS & AI Research** — Latest preprints from `cs.AI`, `cs.LG`, `cs.CL`, `cs.CR`, and `cs.SE`
- **Security Alerts** — CISA Known Exploited Vulnerabilities (KEV) & GitHub Security Advisories

> **Last Refreshed:** `2026-12-22 00:00 UTC` · **Days Tracked:** `2` · **Total Snapshots:** `6`

## Live Trend Dashboard

![Tech & AI Pulse Trends](data/stats/trend_chart.svg)

## Quick Navigation

| Feed | Latest Update | Summary | Raw Data |
|---|---|---|---|
| [Hacker News](feeds/hackernews.md) | `2026-12-21 18:00 UTC` | Avg score `270.3` · `1607` comments | [JSON](data/hackernews/latest.json) · [CSV](data/hackernews/history.csv) |
| [GitHub Radar](feeds/github_radar.md) | `2026-12-21 18:00 UTC` | `40` repos · top `28870★` | [JSON](data/github_radar/latest.json) · [CSV](data/github_radar/history.csv) |
| [arXiv Research](feeds/arxiv.md) | `2026-12-21 18:00 UTC` | `20` latest papers | [JSON](data/arxiv/latest.json) · [CSV](data/arxiv/history.csv) |
| [Security Alerts](feeds/security.md) | `2026-12-21 18:00 UTC` | `1861` KEV CVEs · `15` GHSAs | [JSON](data/security/latest.json) · [CSV](data/security/history.csv) |

**Recent Daily Digests:** [2026-12-22](digests/2026-12-22.md) · [2026-12-21](digests/2026-12-21.md)

## Current Highlights

### Top Hacker News Stories

- [Pi Roam](https://pi.dev/roam) — **202 pts**, 68 comments ([HN](https://news.ycombinator.com/item?id=50993391))
- [4k malicious agent skills on skills.sh deliver a Windows infostealer](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) — **134 pts**, 45 comments ([HN](https://news.ycombinator.com/item?id=50992330))
- [GPT‑Ada helps physicists make progress on decades-old problems](https://openai.com/index/gpt-ada-physics/) — **240 pts**, 67 comments ([HN](https://news.ycombinator.com/item?id=50990663))
- [The Anti-Singularity](https://www.math.columbia.edu/~woit/wordpress/?p=16057) — **146 pts**, 66 comments ([HN](https://news.ycombinator.com/item?id=50991498))
- [Darktable 5.8.0](https://www.darktable.org/2026/12/darktable-5.8.0-released/) — **157 pts**, 45 comments ([HN](https://news.ycombinator.com/item?id=50991037))

### Rising GitHub Repositories

- **AI & ML:** [erkamyaman/sleepytoken](https://github.com/erkamyaman/sleepytoken) (2435★, `Rust`) — Spends your leftover AI tokens while you sleep, turning the ideas in your notes into proj…
- **Developer Tools:** [51bodila/all-uncensored-ai](https://github.com/51bodila/all-uncensored-ai) (8334★, `Python`) — Your own uncensored AI on your computer or phone. One command checks your device, picks t…
- **Security & Privacy:** [Exploit-Garbage/Plumb](https://github.com/Exploit-Garbage/Plumb) (890★, `Python`) — Autonomous multi-agent 0-day vulnerability research system for closed-source, self-hosted…
- **Systems & Cloud:** [anthropics/rattle](https://github.com/anthropics/rattle) (28870★, `Rust`) — No description provided.

### Latest arXiv Preprints

- `cs.LG` [CaRP: Confidence and Reliability in Parsing](http://arxiv.org/abs/2612.31361v1) ([PDF](https://arxiv.org/pdf/2612.31361v1.pdf)) — 2026-12-18
- `cs.CV` [WEAVE: Warp Every Angle via 3D Geometry for Reference-Guided Image Completion](http://arxiv.org/abs/2612.31360v1) ([PDF](https://arxiv.org/pdf/2612.31360v1.pdf)) — 2026-12-18
- `cs.CR` [4-round (resp. 5-round) Luby-Rackoff Construction is--indeed--a qPRP (resp. qSPRP)](http://arxiv.org/abs/2612.31358v1) ([PDF](https://arxiv.org/pdf/2612.31358v1.pdf)) — 2026-12-18
- `cs.LG` [Optimal Sequential Calibration](http://arxiv.org/abs/2612.31356v1) ([PDF](https://arxiv.org/pdf/2612.31356v1.pdf)) — 2026-12-18
- `cs.LG` [Modeling Unseen Data with Structural Curvature Decomposition Generates Accurate Predictions of…](http://arxiv.org/abs/2612.31348v1) ([PDF](https://arxiv.org/pdf/2612.31348v1.pdf)) — 2026-12-18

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
