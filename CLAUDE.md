# CLAUDE.md

Read `Trading/AGENTS.md` first — full project guide, file map, API keys, style rules.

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
- Pipeline: `update_prices.py` → `generate_analysis.py` → GitHub Actions Mon–Fri 06:00/06:10 UTC
- 6 assets: GBP/USD, EUR/USD, XAU/USD (Gold), Silver (via SLV), SPX (via SPY), WTI Oil (via USO)
- AI model: `deepseek/deepseek-v4-flash` via OpenRouter

## Rules

- **News feed uses Yahoo Finance RSS** (`update_news.py`) — do NOT revert to Alpha Vantage (key was rate-limited/revoked).
- Silver proxy is `SLV`, WTI proxy is `USO`, SPX proxy is `SPY` — all Twelve Data free-tier workarounds.
- Update `Trading/CHANGELOG.md` after every meaningful change.
- Update `Trading/KANBAN.md` when items move between columns.
- Never commit `.env` — it holds API keys.

## Secrets

- `.env` holds `TWELVE_DATA_API_KEY` and `OPENROUTER_API_KEY` — never commit.
- GitHub Actions secrets: `TWELVE_DATA_API_KEY`, `OPENROUTER_API_KEY`, `ALPHA_VANTAGE_API_KEY` (kept but unused by news).

## Commands

- Run prices locally: `python update_prices.py` (requires `.env`)
- Run analysis locally: `python generate_analysis.py` (requires `.env`)
- Local calculator (no key needed): `Trading/run_calculator.bat`
- Manual check: open `index.html` in browser (needs `prices-data.js` + `analysis-data.js` present)
