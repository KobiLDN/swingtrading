# Features

## Backlog

### Parked
- **USD/JPY pair expansion** — same; JPY safe-haven and BOJ intervention risk as additional characteristics
- **Sections 12–15 encyclopedia** — local added additional encyclopedia sections; review and publish when stable

---

## Done

- **Initial knowledge base** — `index.md` (GBP/USD swing trading dashboard: OHLC data input template, AI analysis prompt, quick reference card, last analysis placeholder, resource links) + `encyclopedia.md` (full pattern recognition guide: 9 candlestick patterns, 13 chart patterns, S/R detection, RSI/MACD/EMA rules, volume confirmation, GBP/USD characteristics, 0-10 signal scoring system, Python pseudocode for Hammer/support/RSI); content sourced from DeepSeek

- **Python OHLC calculator** — `ohlc_calculator.py`: RSI(14) Wilder smoothing, MACD(12,26,9), EMA(50/200), ATR(14); 9 candlestick pattern detectors; RSI divergence over 20-candle lookback; 0-10 signal score per encyclopedia rules; pre-filled AI prompt block output; supports Twelve Data + Alpha Vantage JSON formats; `ohlc_data.json` sample, `run_calculator.bat` double-click runner

- **Project documentation** — `AGENTS.md` (project purpose, full file structure, workflow, data sources, scoring quick reference, expansion guide) + `CHANGELOG.md` + `FEATURES.md`

- **Prompt templates** — `prompt_template.md` with 3 variants: Quick Scan (1-4 outputs, one-liner verdict), Full Deep Analysis (10 questions + entry/SL/TP/invalidation), Entry/Exit Only (clean numbers only); tips table for best practices

- **Trade log** — `trade_log.md` with Active and Closed trade tables, setup code key, outcome key, monthly summary, and logging rules (only log score ≥5 setups)

- **Automated pipeline** — `update_prices.py` fetches 200 daily OHLC candles from Twelve Data, calculates EMA/RSI/MACD/ATR/patterns/score, writes `prices-data.js` + `prices.json`; `generate_analysis.py` calls OpenRouter (DeepSeek v4 Flash), parses structured BUY/SELL/WAIT decision with S/R levels, writes `analysis-data.js` + `last_analysis.md`; GitHub Actions runs both scripts Mon–Fri at 06:00 and 06:10 UTC

- **Live HTML dashboard** — `index.html` on GitHub Pages: Lightweight Charts candlestick chart with EMA 50/200 lines and AI S/R price lines; RSI bar; MACD panel; 0-10 signal score with breakdown table; 9-pattern checklist with ✓/✗ and signal direction; AI analysis panel (decision, confidence, entry, SL, targets, risk/reward, invalidation); in-browser OHLC paste calculator (full JS port of `update_prices.py` — no API key needed); copy-prompt builder with step-by-step instructions; collapsible "How to use" guide; trend badge with EMA criteria; ATR explained as stop loss sizing guide

- **In-browser OHLC calculator** — full JS port of `update_prices.py` indicator logic embedded in `index.html`; supports Twelve Data, Alpha Vantage, and plain array formats; recalculates all indicators and updates the chart instantly on paste

- **Beginner context layer** — plain-English explanations throughout: RSI/MACD/EMA/ATR definitions in `encyclopedia.md`; score breakdown showing contributing factors; pattern signal direction; confidence sub-labels; R/R explanation; 4-step how-to guide on dashboard

- **Encyclopedia HTML** — full styled HTML version of encyclopedia at `Trading/encyclopedia.html`; fixed left sidebar nav (11 sections, active link scroll spy, smooth scroll); sections 10 (Market Regime) and 11 (Risk Management) added; LAGGING badges on RSI/MACD/EMA; AVWAP sub-section; weekend gap risk in GBP/USD characteristics; recommended reading (12 traders, Market Wizards series, trader archetypes)

- **Encyclopedia expanded (Ariyan's advice)** — VWAP/Anchored VWAP concept; lagging indicator warnings on all momentum indicators; Section 10 Market Regime (trending vs consolidation, regime filter rule, variable isolation for backtesting); Section 11 Risk Management (1–2% rule, position size formula with worked example, R/R minimums, full risk rules table)

- **Multi-asset pipeline (Step 1)** — `update_prices.py` rewritten with `ASSET` env var support; writes `prices-data-{slug}.js` + `window.PRICES_DATA_{SLUG}` per asset (GBP/USD, XAU/USD, SPY); asset config adds `pip_mult`, `pip_label`, `pip_value`, `decimals`, `slug` fields; backward-compat legacy files still written for GBP/USD; `generate_analysis.py` reads `prices-{slug}.json`, writes `analysis-data-{slug}.js` per asset; both GitHub Actions workflows loop over all 3 assets; placeholder JS files committed so page doesn't 404 before first Action run

- **SPX data fix** — `SPX500USD` invalid on Twelve Data free tier; switched to `SPY` (SPDR S&P 500 ETF, 99.9%+ correlation) as proxy in `update_prices.py`, `generate_analysis.py`, and both GitHub Actions workflow files

- **Dashboard asset selector (Step 2)** — asset selector pills in `index.html` header (GBP/USD · XAU/USD · SPX); `switchAsset()` swaps globals and re-renders all panels; asset-specific characteristics block (session times vs Gold drivers vs SPX earnings); ATR label and chart title dynamic; position calculator uses `pip_value` from data; `buildPrompt` uses `d.symbol` and `d.pip_label`

- **Dashboard widgets (Step 3)** — regime tag (Trending ↑/↓ / Consolidating / Ranging badge from EMA alignment) shown on signal score card; position size calculator widget (account size + risk % + stop distance → position size in units/lots)

- **Economic calendar widget** — `update_calendar.py` new script — Twelve Data `/economic_calendar` endpoint, filters USD/GBP/EUR high-impact events, writes `calendar-data.js`; calendar warning banner for today's events + 7-day events table card on dashboard; both GitHub Actions workflows include calendar step

- **Backtesting script (Step 5)** — `Trading/backtest.py` fetches 730 daily GBP/USD candles, runs all 9 pattern detectors across full history, measures outcomes at 5/10/20 candle horizons, classifies each signal by regime (Trending ↑/↓ / Consolidating / Ranging); outputs `Trading/backtesting.md` with 6-section report (by pattern, by hold period, by regime, pattern×regime matrix, year-by-year, key findings)

- **Shared CSS standardisation** — `styles/site.css` created as single source of truth for header/nav styles; all 3 pages link to it; fixed encyclopedia header bounce (wrong `max-width` + `justify-content:space-between`); standardised `theme-btn` across all pages

- **Encyclopedia search + EMA expansion + collapsible sidebar** — full-width sticky search bar with `/` shortcut, ESC clear, amber highlights, match count; EMA 50/200 section fully expanded for beginners (formula, SMA vs EMA comparison, weight cards, time-context cards, self-fulfilling prophecy); collapsible Books and Momentum sidebar sections with chevron animation; sub-nav items for RSI(14), MACD(12,26,9), EMA 50/200, ATR(14), AVWAP

- **Traders sidebar + Wikipedia links** — `Trading/traders.html` sticky sidebar replaces jump-chip grid with 10 traders grouped by archetype (Quant / Macro / Technical / Value / Trend), colour dots matching card border colours, scroll spy highlights active trader; Wikipedia link on every trader card; Back to top button in sidebar

- **Inline explainer panels** — full-width horizontal grid cards below chart (EMA 50/200, Golden Cross), calendar (per-asset: CPI/ECB/GBP GDP for GBP/USD; real yields/FOMC/NFP/DXY for XAU; FOMC/CPI/GDP/earnings for SPX), and indicators (RSI, divergence, MACD, signal score); layout switches with asset pill; 1440px max-width across all 3 pages for 1080p

- **Enriched Copy AI Prompt** — 5 sections: technical indicators, existing AI verdict (DeepSeek decision/entry/stop/targets/invalidation/R/R), upcoming high-impact calendar events with forecast + previous, news sentiment score + top 3 headlines, task instructions referencing all context

- **Dual-source economic calendar** — `update_calendar.py` fetches from Forex Factory JSON (primary, no API key, always populated) and Twelve Data (supplementary); events merged and deduplicated by date/currency/title; `nextweek.json` 404 handled gracefully; calendar card now reliably shows events every week

- **Sims multi-agent integration** — `generate_analysis.py` writes `sims/topic-{slug}.txt` after each daily analysis run; one-paragraph debate prompt covering signal score, AI verdict, entry/stop/targets, R/R, indicators, patterns, and invalidation with a challenge question; workflow commits all three files (`sims/topic-gbpusd.txt`, `sims/topic-xauusd.txt`, `sims/topic-spx.txt`) so raw GitHub URLs are always live for the Sims Load button

- **Price Overview 3-col layout** — Price data, About This Asset (per-asset description, key drivers, session hours, pip value — switches with asset pill), AI Quick Verdict mini card (BUY/SELL/WAIT, confidence, entry, stop, target 1, R/R); all three in an equal-width `overview-grid`

- **Candlestick Patterns horizontal + guide** — Pattern list now flex-wrap so patterns tile side by side; full-width Pattern Guide card below explains all 9 patterns (Hammer, Shooting Star, Bullish/Bearish Engulfing, Doji, Morning Star, Evening Star, Bullish/Bearish Harami) in auto-fit grid

- **News sentiment feed (Step 4 complete) — SUPERSEDED 2026-07-20: now Yahoo Finance RSS, Alpha Vantage is no longer used (see the Yahoo entry below); kept as history** — `update_news.py` fetched Alpha Vantage `NEWS_SENTIMENT` for `FOREX:GBPUSD`, `FOREX:XAUUSD`, and `EQUITY:SPY`; 8 latest articles per asset with per-ticker sentiment score, source, timestamp, and summary; writes `news-data.js`; `generate-analysis.yml` runs it daily at 06:10 UTC using `ALPHA_VANTAGE_API_KEY` secret; dashboard shows news card below economic calendar — switches per asset pill, Bullish/Bearish/Neutral badge, clickable headline links; hidden when no data

- **EUR/USD + Silver assets, 6-asset dashboard finalised** — GBP/USD, EUR/USD, XAU/USD, Silver, SPX (SPY), WTI (USO); EUR/USD uses direct Twelve Data symbol; Silver and WTI both required ETF proxies after their direct symbols (`XAG/USD`, `WTI/USD`, `USOIL`) all 404'd on the free tier — switched to `SLV` (iShares Silver Trust) and `USO` (US Oil Fund) respectively, same pattern as SPY for SPX; full pipeline + news + per-asset explainer coverage for both

- **STRICT branch/push rules codified** — `Trading/BRANCHES.md` rewritten: all work must land on the dev branch (`claude/friendly-dijkstra-lBUrd`) first and get checked on its Cloudflare preview URL; pushing to `main` (live) requires asking Kobi first every time; same rules mirrored at the top of `Trading/AGENTS.md`; GitHub Actions bots are the only exception (their daily data commits go straight to main)

- **News feed switched to Yahoo Finance RSS** — Alpha Vantage `NEWS_SENTIMENT` returning 403; `update_news.py` rewritten to use Yahoo Finance RSS (no API key, always populated); per-asset ticker map (GBP/USD→GBPUSD=X, EUR/USD→EURUSD=X, XAU→GC=F, Silver→SLV, SPX→SPY, WTI→USO); calendar week-window widened to always fetch current + next week regardless of day

- **Trend label accuracy fix** — `update_prices.py` classifier expanded from 4 cases to 9; now factors price position relative to both EMAs, not just EMA50 vs EMA200 relationship; correctly shows BEARISH BIAS when price is below both EMAs even if EMA50 > EMA200

- **Header brand left-aligned** — `styles/site.css` `.header-inner` margin removed so brand/nav sit at left edge, consistent with sidebar layout

- **Liang Wenfeng trader profile** — DeepSeek founder / High-Flyer Capital quant hedge fund; card added to Traders page under Quant Pioneer; stats, philosophy, and swing trading lesson included

- **Analysis workflow null-content guard** — `generate_analysis.py` raises descriptive error on empty OpenRouter response instead of crashing with `TypeError` in `parse_response`

- **Trade log page** — `Trading/trade-log.html` renders `Trading/trade_log.md` (stats, active and closed trades, monthly summary, keys, rules, empty state); header link on all pages; on the dev branch until Kobi OKs main

- **USD/JPY as 7th asset** — full pipeline (prices, analysis, news), dashboard pill and JPY context, JPY calendar events (BoJ), JPY-aware position sizing (`pip_value` = 0.01 / price); on the dev branch until Kobi OKs main

- **Forward test** — every daily AI call saved and scored 1 and 5 candles later (direction, target-vs-stop, WAIT missed moves); dashboard card with hit-rates and recent calls; 577 real past calls backfilled from git history; on the dev branch until Kobi OKs main
- **Up/down-day heatmap (#15)** — per-asset grid of green/red weekdays (close vs previous weekday close) shaded by the move in ATR units, tap/hover detail, stats strip (% up days, current and longest runs, best/worst day, average up vs down day); price fetch raised to 400 candles with a year of `[date, close, atr]` history in each price file; on the dev branch until Kobi OKs main
- **Headlines mentioning Trump (#13)** — the daily news run collects media headlines that mention him from all our Yahoo feeds plus S&P 500, dollar index and oil futures feeds, keeps 14 days; dashboard card with links and which feeds carried each; on the dev branch until Kobi OKs main
- **Unusual options activity (#16)** — daily scan of SPY, USO and SLV option chains (CBOE free delayed data) for contracts trading over 3× open interest with large premium; top 10 per ticker on a card for SPX, Oil and Silver; on the dev branch until Kobi OKs main
- **"Jump to" dropdown on phones (#22)** — Traders and Encyclopedia get a pinned section dropdown on small screens, built from their side menus; on the dev branch until Kobi OKs main
