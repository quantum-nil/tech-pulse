# Setup Guide — Tech & AI Pulse

This project runs **100% automatically on GitHub Actions** with **zero external API keys** and **zero Python dependencies**.

## 1. Create a GitHub Repository

1. Create a **new public repository** on GitHub named `tech-pulse` (or any name you like).
   > **Important:** Do *not* initialize it with a README or `.gitignore` on GitHub so you can push cleanly.
2. Push this local repository:

```powershell
cd C:\Users\Nilavra\.gemini\antigravity\scratch\tech-pulse
git remote add origin https://github.com/<YOUR_USERNAME>/tech-pulse.git
git branch -M main
git push -u origin main
```

## 2. Enable GitHub Actions Write Permissions

1. Go to your repo on GitHub → **Settings** → **Actions** → **General**.
2. Scroll to **Workflow permissions**.
3. Select **Read and write permissions** and click **Save**.

## 3. Make Automated Commits Count on Your Contribution Graph

GitHub only counts commits on your profile contribution graph when:
- They are committed to the **default branch (`main`)**.
- The commit **author email matches a verified email** on your GitHub account (or your GitHub `noreply` email).

By default, the workflows automatically use:
- Name: `github.actor`
- Email: `<github.actor_id>+<github.actor>@users.noreply.github.com`

If you want to specify a different verified email explicitly, add two repository secrets under **Settings → Secrets and variables → Actions**:
- `COMMIT_NAME` — your GitHub display name or username
- `COMMIT_EMAIL` — your verified GitHub email (or `ID+username@users.noreply.github.com` from **Settings → Emails**)

## 4. Test Immediately

1. Go to the **Actions** tab in your repository.
2. Select **Tech Pulse — Hourly Feed Collectors** → **Run workflow** (check `run_all` to run all 4 feeds).
3. Then run **Tech Pulse — Digest, Chart & README Refresh** → **Run workflow**.

## Commit Cadence

Each collector only commits when **real upstream data actually changes** (checked via SHA-256 content hashing):

| Feed / Task | Schedule | Max Commits / Day | Files Updated |
|---|---|---:|---|
| Hacker News | Every hour (`:07`) | 24 | `data/hackernews/`, `feeds/hackernews.md` |
| GitHub Radar | Every 2 hours (rotating 4 categories) | 12 | `data/github_radar/`, `feeds/github_radar.md` |
| arXiv CS/AI | Every 4 hours | 6 | `data/arxiv/`, `feeds/arxiv.md` |
| Security Alerts (CISA KEV + GHSA) | Every 4 hours | 6 | `data/security/`, `feeds/security.md` |
| Digest + Chart + README | Every 6 hours (3 focused commits/run) | 12 | `digests/`, `data/stats/`, `README.md` |

Typical real-world output: **~35–50 focused, meaningful commits/day**.
