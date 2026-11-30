# CLAUDE.md

Read `HANDOFF.md` first — last session's state of play, what's waiting, what's next.
Then read `Trading/AGENTS.md` — full project guide, file map, API keys, style rules.

## ⛔ Push rules (read before every push)

1. **All work goes to `claude/friendly-dijkstra-lBUrd` first.** Check on the dev preview before anything touches live.
   - Dev preview: https://claude-friendly-dijkstra-lbu.swingtrading.pages.dev
2. **NEVER push to `main` without asking Kobi.** Main = instant live deploy.
   - Live site: https://swingtrading.pages.dev
3. Exception: GitHub Actions daily data commits go to main automatically — expected and allowed.

```bash
git push origin claude/friendly-dijkstra-lBUrd   # always
# only after Kobi says yes:
git push origin claude/friendly-dijkstra-lBUrd:main
```

## Project facts

- GitHub Pages static site — `main` branch root; also deployed via Cloudflare Pages
- Pipeline: `update_prices.py` → `generate_analysis.py` → GitHub Actions Mon–Fri: prices scheduled 05:37 UTC, analysis starts when prices finish (often hours late; #27)
- 7 assets: GBP/USD, EUR/USD, USD/JPY, XAU/USD (Gold), Silver (via SLV), SPX (via SPY), WTI Oil (via USO)
- AI model: `deepseek/deepseek-v4-flash` via OpenRouter

## Rules

- **News feed uses Yahoo Finance RSS** (`update_news.py`) — do NOT revert to Alpha Vantage (key was rate-limited/revoked).
- Silver proxy is `SLV`, WTI proxy is `USO`, SPX proxy is `SPY` — all Twelve Data free-tier workarounds.
- Update `Trading/CHANGELOG.md` after every meaningful change.
- Keep `docs/DECISIONS.md`, `docs/ISSUES.md` and the Decision Desk in step when items move (KANBAN.md was retired).
- Never commit `.env` — it holds API keys.

## Handoff (keeps cloud and local on the same page)

- Start of every session: pull `main`, then read `HANDOFF.md`.
- End of every session: update `HANDOFF.md` (last active, branches, just done, waiting on Kobi, next). Commit it on the dev branch, then ask Kobi before it goes to `main` — local only sees it once it is on `main`.
- Both the cloud and local sessions do this. If both edited it, merge the two; never overwrite the other session's notes.
- Say which session wrote it in the "Last active" line.

## Secrets

- `.env` holds `TWELVE_DATA_API_KEY` and `OPENROUTER_API_KEY` — never commit.
- GitHub Actions secrets: `TWELVE_DATA_API_KEY`, `OPENROUTER_API_KEY`, `ALPHA_VANTAGE_API_KEY` (kept but unused by news).

## Decision Desk

- Page: `desk/swingtrading-decision-desk.html`, private artifact https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq
- Republish after every change (omit `capabilities` so `comments` carries forward). The record behind it is `docs/DECISIONS.md`; the page is only a view of it.
- Choices that are mine go on the Desk as a card with options and a recommended one; keep working on other things.
- "Add issue" = log it in `docs/ISSUES.md` as open + a waiting card on the Desk. Build it only when I say so.
- **Always log issues.** Any problem you notice while working (a bug, a failing or empty feed, a risk, a stale doc) goes in `docs/ISSUES.md` as open with a Desk card, even if I did not ask and even if it is not yours to fix now. Log it with the evidence; fix it only when I say so.
- Answers arrive as artifact comments sent to Claude ("Decision Desk answers: ..."). Reply "On it", do the work, reply with result, resolve.
- **One session per answer.** Before building from a Desk answer, read the whole comment thread. If another Claude session has already replied "On it", leave it to them. Otherwise post your own "On it" first; if the tool rejects it as a duplicate, someone has just claimed it, so stop. (Both sessions got the same #7 answer once and built the page twice.)
- After each batch of work: a "Try the latest build" card. When I answer "all fine": mark tested and remove the card.
- At the start of a session: read `docs/DECISIONS.md`, `git log` and the Desk's comments; refresh the Desk; summarize.
- Nothing private on the page: no keys, passwords or personal details.

## Commands

- Run prices locally: `python update_prices.py` (requires `.env`)
- Run analysis locally: `python generate_analysis.py` (requires `.env`)
- Local calculator (no key needed): `Trading/run_calculator.bat`
- Manual check: open `index.html` in browser (needs `prices-data.js` + `analysis-data.js` present)
