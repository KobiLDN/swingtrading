# Agent Guide (Read First)

This file is for any AI or human contributor working in this repo. It describes the entire project so it can be understood or recreated from scratch.

---

## ⛔ STRICT PUSH RULES (see `Trading/BRANCHES.md`)

1. **All work goes to the dev branch (`claude/friendly-dijkstra-lBUrd`) FIRST** — test on the Cloudflare dev preview (https://claude-friendly-dijkstra-lbu.swingtrading.pages.dev) before anything touches live.
2. **NEVER push to `main` without asking Kobi for permission** — main deploys instantly to the live site (https://swingtrading.pages.dev). Ask, wait for a yes, then push.

Only the GitHub Actions bots may push to main without asking (daily data updates).

---

## What This Project Is

A **live multi-asset swing trading dashboard and knowledge base** hosted on Cloudflare Pages and GitHub Pages, with a fully automated daily data pipeline powered by GitHub Actions, Python, and an OpenRouter AI model covering **6 assets: GBP/USD, EUR/USD, XAU/USD (Gold), Silver (via SLV ETF), SPX (via SPY ETF), WTI Crude (via USO ETF)**.

Every weekday from 05:37 UTC (GitHub often starts scheduled runs late; see #27):
1. GitHub Actions fetches 400 daily OHLC candles from Twelve Data for all 7 assets (200 until 2026-11-30)
2. Python calculates all indicators (RSI, MACD, EMA 50/200, ATR) and detects 9 candlestick patterns per asset
3. Structured prompts are sent to DeepSeek via OpenRouter — one per asset — returning BUY/SELL/WAIT decisions with entry, SL, targets, R:R, score, and full analysis
4. Economic calendar events are fetched from Forex Factory (no API key) and deduplicated
5. Latest news headlines are fetched from Yahoo Finance RSS feeds for each asset ticker (no API key required)
6. Results are written as JS data files, sims debate prompts, and committed back to the repo
7. Cloudflare Pages and GitHub Pages serve the live dashboard automatically

There is also an **in-browser OHLC calculator** on the dashboard for manual analysis without any API key.

---

## Read Order Before Editing

1. `Trading/AGENTS.md` (this file)
2. `Trading/CHANGELOG.md` (newest entry first)
3. `Trading/FEATURES.md` (backlog of planned work, structured in 5 steps)
4. `README.md` (repo root — live site URL, secrets table, setup guide)
5. `index.html` (the live dashboard — main entry point)
6. `update_prices.py` + `generate_analysis.py` (the automation pipeline)
7. `Trading/encyclopedia.md` + `Trading/encyclopedia.html` (pattern knowledge base)

---

## Project Structure

```
SwingTrading/                           ← repo root (GitHub Pages serves from here)
├── index.html                          ← live dashboard (main page)
├── prices-data.js                      ← auto-generated: window.PRICES_DATA = {...}
├── analysis-data.js                    ← auto-generated: window.ANALYSIS_DATA = {...}
├── prices.json                         ← intermediate data file (read by generate_analysis.py)
├── last_analysis.md                    ← human-readable version of latest AI analysis
├── update_prices.py                    ← Step 1: fetches OHLC + calculates indicators
├── generate_analysis.py                ← Step 2: calls OpenRouter AI, writes analysis
├── requirements.txt                    ← Python deps: pandas numpy requests python-dotenv
├── README.md                           ← setup guide, secrets table, live URL
├── .gitignore                          ← ignores .env
├── .github/
│   └── workflows/
│       ├── update-prices.yml           ← GitHub Action: runs update_prices.py Mon-Fri, scheduled 05:37 UTC
│       └── generate-analysis.yml      ← GitHub Action: runs generate_analysis.py when Update Prices finishes
└── Trading/                            ← knowledge base + local tools
    ├── AGENTS.md                       ← you are here; read first
    ├── CHANGELOG.md                    ← all changes, newest first
    ├── FEATURES.md                     ← backlog + done, in 5 numbered steps
    ├── encyclopedia.md                 ← pattern detection rules (source of truth)
    ├── encyclopedia.html               ← styled HTML version of encyclopedia.md (live at /Trading/encyclopedia.html)
    ├── index.md                        ← original markdown dashboard (pre-HTML era)
    ├── ohlc_calculator.py              ← local calculator: reads ohlc_data.json, no API key needed
    ├── ohlc_data.json                  ← paste raw OHLC data here for local calculator
    ├── analysis_output.txt             ← output from ohlc_calculator.py
    ├── prompt_template.md              ← copy-paste prompt for manual AI analysis
    ├── trade_log.md                    ← manual trade journal
    ├── requirements.txt                ← local pip deps for ohlc_calculator.py
    └── run_calculator.bat              ← Windows batch file to run ohlc_calculator.py
```

---

## File Purposes

### `index.html` — Live Dashboard
Served directly by GitHub Pages. Single-page app with:
- **Candlestick chart** (Lightweight Charts v4.2) with EMA 50/200 lines + AI S/R price lines
- **RSI panel** (bar chart, overbought/oversold bands)
- **MACD panel** (line + signal + histogram)
- **Pattern checklist** — 9 patterns with ✓/✗ detected status
- **Signal score** (0-10) with breakdown by factor
- **AI analysis panel** — decision badge, confidence, entry, SL, T1/T2, R:R, score, full narrative, invalidation level
- **In-browser OHLC calculator** — full JS port of Python logic; paste raw OHLC, runs instantly without any API key
- **Copy-prompt builder** — builds a structured analysis prompt from current data
- **Collapsible how-to guide**
- **Dark/light theme toggle**

Loads `prices-data.js` and `analysis-data.js` as `<script>` tags. All indicator math (RSI, MACD, EMA) is also replicated client-side.

### `prices-data.js` — Price Data (auto-generated)
Written by `update_prices.py`. Format: `window.PRICES_DATA = { candles: [...], indicators: {...}, patterns: [...], score: N, meta: {...} }`. Committed by GitHub Actions.

### `analysis-data.js` — AI Analysis (auto-generated)
Written by `generate_analysis.py`. Format: `window.ANALYSIS_DATA = { decision, confidence, entry, stop_loss, target_1, target_2, risk_reward, score, analysis, invalidation, ... }`. Committed by GitHub Actions.

### `update_prices.py` — Price Fetcher + Indicator Calculator
- Fetches 400 daily candles from Twelve Data (`/time_series` endpoint); raised from 200 on 2026-11-30 for the up/down-day heatmap (#15). Twelve Data returns Saturday/Sunday candles for forex (every weekend) and gold (some); since 2026-11-30 they are dropped right after the fetch, before any indicator (#25). That leaves about 285 weekdays for forex, still a full year plus warm-up. The longer history also gives EMA(200) a proper warm-up, so trend labels can differ slightly from the 200-candle days
- Calculates: RSI(14) Wilder smoothing, MACD(12,26,9), EMA(50), EMA(200), ATR(14)
- Detects 9 candlestick patterns: Hammer, Inverted Hammer, Shooting Star, Hanging Man, Bullish Engulfing, Bearish Engulfing, Morning Star, Evening Star, Doji
- Detects RSI divergence (20-candle lookback)
- Computes 0–10 signal score
- Writes `prices-data.js` and `prices.json`. Payload keeps `candles` (last 100, OHLC, for the chart) and `history` (last 366 days as `[date, close, atr]`, for the heatmap)
- Env var required: `TWELVE_DATA_API_KEY`

### `generate_analysis.py` — AI Analysis Generator
- Reads `prices.json`
- Builds a structured prompt with last 5 candles, all indicators, detected patterns, score
- Calls OpenRouter API → model: `deepseek/deepseek-v4-flash`
- Parses response for: DECISION / CONFIDENCE / ENTRY / STOP_LOSS / TARGET_1 / TARGET_2 / RISK_REWARD / SCORE / ANALYSIS / INVALIDATION
- Writes `analysis-data.js` and `last_analysis.md`
- Env var required: `OPENROUTER_API_KEY`

### GitHub Actions Workflows
Both workflows live in `.github/workflows/` and require `permissions: contents: write` (so the bot can push generated files back).

| Workflow | Schedule | Steps |
|----------|----------|-------|
| `update-prices.yml` | Mon–Fri 05:37 UTC (cron; often starts late) | checkout → setup Python → pip install → run update_prices.py → commit prices-data.js + prices.json |
| `generate-analysis.yml` | When Update Prices finishes successfully (`workflow_run`), or by hand | checkout → setup Python → pip install → run generate_analysis.py → commit analysis-data.js + last_analysis.md |

The 10-minute gap ensures `prices.json` exists before `generate_analysis.py` reads it.

### `Trading/ohlc_calculator.py` — Local Calculator
- No API key required
- Reads `Trading/ohlc_data.json` (paste raw OHLC data there)
- Calculates same indicators as `update_prices.py`
- Outputs full analysis + a pre-filled AI prompt to console and `Trading/analysis_output.txt`
- Run via `Trading/run_calculator.bat` on Windows

### `Trading/encyclopedia.html` — Knowledge Base (HTML)
Styled version of `encyclopedia.md`. Fixed left sidebar nav with 15 sections, IntersectionObserver scroll spy, dark/light theme matching dashboard. Sections: Candlestick Patterns, Chart Patterns, S&R, Momentum (RSI/MACD/EMA), Volume, GBP/USD Characteristics, Scoring System, Pseudocode, Books/Reading, Market Regime, Risk Management. Live at: https://kobildn.github.io/swingtrading/Trading/encyclopedia.html

---

## API Keys & Secrets

| Secret name (GitHub) | Used by | Where to get |
|----------------------|---------|--------------|
| `TWELVE_DATA_API_KEY` | `update_prices.py` | https://twelvedata.com/ (free tier) |
| `OPENROUTER_API_KEY` | `generate_analysis.py` | https://openrouter.ai/ |

Both must be set in **GitHub repo → Settings → Secrets and variables → Actions**.
For local development, create a `.env` file in the repo root (already in `.gitignore`):
```
TWELVE_DATA_API_KEY=your_key_here
OPENROUTER_API_KEY=your_key_here
```

---

## Signal Scoring Quick Reference

| Score | Decision |
|-------|----------|
| 8–10 | Strong BUY or SELL — take trade |
| 5–7 | WATCH — wait for confirmation |
| 0–4 | NO TRADE — insufficient confluence |

Score breakdown (max 10):
- Strong chart pattern detected: +4 / candlestick pattern: +2
- RSI overbought/oversold: +2 / RSI divergence: +3
- MACD histogram momentum: +1
- At key S/R level: +1

---

## How to Recreate This Project from Scratch

1. Create a GitHub repo, enable Pages from main branch root
2. Add both API keys as repo secrets (see table above)
3. Copy all files from this repo — the directory structure is exactly as shown above
4. The two GitHub Actions workflows will auto-run each weekday morning
5. On first run, manually trigger both workflows in order (update-prices first, then generate-analysis) to populate the data files
6. Visit `https://<username>.github.io/<repo>/` — the dashboard will show live data

---

## Supported Assets

| Asset | ASSET env var | Slug | Proxy / note |
|-------|---------------|------|--------------|
| GBP/USD (Cable) | `GBP/USD` (default) | `gbpusd` | Direct Twelve Data |
| EUR/USD (Fiber) | `EUR/USD` | `eurusd` | Direct Twelve Data |
| USD/JPY (Gopher) | `USD/JPY` | `usdjpy` | Direct Twelve Data. Quote currency is JPY: pip = 0.01, so `pip_value` (USD per unit per pip) is computed as `0.01 / price` at fetch time |
| Gold | `XAU/USD` | `xauusd` | Direct Twelve Data |
| Silver | `SLV` | `xagusd` | iShares Silver Trust ETF (XAG/USD 404s on free tier) |
| S&P 500 | `SPY` | `spx` | SPDR S&P 500 ETF (99.9%+ correlation) |
| WTI Crude Oil | `USO` | `oil` | United States Oil Fund ETF |

**Timeframe:** Daily (400 candles). **AI model:** `deepseek/deepseek-v4-flash` via OpenRouter. **Typical swing duration:** 3–10 days.

---

## Multi-Asset Configuration

The pipeline supports seven instruments. Set the `ASSET` env var before running either Python script:

| ASSET env var | Slug | Output files |
|---------------|------|-------------|
| `GBP/USD` (default) | `gbpusd` | `prices-data-gbpusd.js`, `prices-data.js` (compat) |
| `EUR/USD` | `eurusd` | `prices-data-eurusd.js` |
| `XAU/USD` | `xauusd` | `prices-data-xauusd.js` |
| `SLV` | `xagusd` | `prices-data-xagusd.js` |
| `SPY` | `spx` | `prices-data-spx.js` |
| `USO` | `oil` | `prices-data-oil.js` |

JS globals: `window.PRICES_DATA_GBPUSD`, `window.PRICES_DATA_EURUSD`, `window.PRICES_DATA_XAUUSD`, `window.PRICES_DATA_XAGUSD`, `window.PRICES_DATA_SPX`, `window.PRICES_DATA_OIL`

## Economic Calendar

`update_calendar.py` fetches the **Forex Factory** JSON feeds (no API key needed) and deduplicates by normalised (date, currency, title prefix). Forex Factory gives New York times with an offset; they are converted to UTC before the date and time are stored (#28, 2026-11-30), so `date`, `time`, `today` and `past` are all UTC. The Twelve Data `/economic_calendar` source was removed on 2026-11-30 (#20): it returned 404 on every run and used one of the free plan's 8 calls a minute. Fetches the current week (Mon–Sun). It also asks for next week's file, but that has returned 404 on every run since at least 2026-09-22, so the calendar shows this week only and the dashboard card says so (#26, Kobi chose to accept this). If the file ever comes back, its events are picked up automatically. Runs in the `update-prices.yml` workflow after the price fetches. Writes `calendar-data.js` → `window.CALENDAR_DATA`. Dashboard shows a warning banner for same-day events and a collapsible events table.

## Unusual options activity (#16)

`update_options.py` reads CBOE's free delayed option chains (`https://cdn.cboe.com/api/global/delayed_quotes/options/{SPY,USO,SLV}.json`, no key) in the `update-prices.yml` run, so the volumes are the previous US session's. A contract is flagged when volume > 3× open interest (or open interest is 0), volume ≥ 500 and premium (volume × price × 100, price = last trade or bid/ask mid) ≥ $1M for SPY, $100k for USO and SLV; expired contracts skipped. Writes `options-data.js` → `window.OPTIONS_DATA` (top 10 by premium per ticker, plus counts and flagged call/put premium). Dashboard card shows only on SPX, Oil and Silver. It shows size, not who traded or which side. 13 tests: `python -m unittest Trading/test_options.py`. The CBOE format was not checked live (the cloud session can't reach it); if the first run fails, the card says so.

## Up/down-day heatmap (#15)

Dashboard card below News Sentiment, follows the asset pill. Built in the page (`renderHeatmap` in `index.html`) from the payload's `history`; older payloads without it fall back to the 100 chart candles with ATR(14) worked out the same way as `update_prices.py`.
- **Green/red:** each weekday's close vs the previous weekday's close. Saturday/Sunday candles are skipped, so Monday is compared with Friday (#25).
- **Shade:** the move in units of the previous trading day's ATR: pale under 0.3×, mid 0.3–1×, solid over 1×. Grey if unchanged.
- **Layout:** weeks as columns (oldest left, scrolled to the newest), Mon–Fri rows, month labels on top; tap or hover a day for its date, close, move in pips/points and % and the ATR multiple.
- **Stats:** % of days up, current run, longest up and down runs, best and worst day, average up day vs average down day. A note says it shows what happened, not a pattern to trade.

## Forward Test

`update_forecasts.py` runs in `generate-analysis.yml` after the analysis and news steps. It saves each day's AI call and scores older calls against what the market did next, writing `forecast-data.js` (`window.FORECAST_DATA`, one record per asset per day). The dashboard shows it as the "Forward test" card under the AI Analysis card.

- **Reference price** is the price the AI was shown (`price` in `prices-{slug}.json`), not the candle's final close, because forex and gold candles are still forming when the analysis runs. The AI's own "entry" is ignored (it matches the shown price in 96% of calls).
- **Horizons:** 1 and 5 daily candles later. Until 2026-11-30 forex and gold data included weekend candles, so calls scored before then count 5 calendar days for those assets; from then on weekend candles are dropped (#25) and 5 candles means 5 trading days.
- **Direction right:** the close at the horizon is on the called side. **Plan:** within 5 candles, did target 1 or the stop get touched first (both in one candle counts as the stop)? **WAIT** is not scored; we count how often price still moved over 1 ATR.
- `Trading/backfill_forecasts.py` is a one-off that rebuilt the history from git (the clone must be unshallowed first: `git fetch --unshallow`). `Trading/test_forecasts.py` holds the hand-checked scoring tests: `python -m unittest Trading/test_forecasts.py`.

## News Feed

`update_news.py` fetches the latest headlines from Yahoo Finance RSS for each of the seven assets (no API key required). Ticker map: GBP/USD→`GBPUSD=X`, EUR/USD→`EURUSD=X`, USD/JPY→`JPY=X`, XAU/USD→`GC=F` (falls back to `GLD` if that returns nothing; the code had `XAUUSD=X` until 2026-11-30, which returned 0 headlines on every run, #19), Silver→`SLV`, SPX→`SPY`, WTI→`USO`. Runs in the `generate-analysis.yml` workflow. Writes `news-data.js` → `window.NEWS_DATA`. Dashboard news card switches content per asset.

**Headlines mentioning Trump (#13):** the same run scans every item of every feed (not only the 8 shown per asset), plus three broad feeds used only for this (`^GSPC`, `DX-Y.NYB`, `CL=F`; not verified to return headlines), for the whole word "Trump" in the title or summary. Matches are merged with the previous file's list by URL (a story from two feeds is listed once with both tagged in `feeds`), kept for 14 days, newest first, at most 20, in `NEWS_DATA.trump`. Media coverage only: his own posts on Truth Social have no official API. Dashboard card "Headlines mentioning Trump" below News Sentiment, the same for every asset.

> **Do not revert to Alpha Vantage** — the free-tier key was revoked/rate-limited and is no longer functional.

## Backtesting

`Trading/backtest.py` fetches 730 daily candles (≈2yr) for GBP/USD, runs all 9 pattern detectors across the full history, and measures outcomes at 5/10/20 candle horizons. Results are written to `Trading/backtesting.md`. Run manually: `TWELVE_DATA_API_KEY=xxx python Trading/backtest.py`

## Pending Work

See `Trading/FEATURES.md` for the full backlog. The core 5-step roadmap is now complete:

- ✅ **Step 1+2**: Multi-asset pipeline — XAU/USD + SPX500 added; asset selector pills in header
- ✅ **Step 3**: Regime badge + position size calculator on dashboard
- ✅ **Step 4**: Economic calendar — `update_calendar.py`, warning banner + events card on dashboard
- ✅ **Step 5**: Backtesting script — `Trading/backtest.py` (2yr data, 9 patterns, 3 hold periods, regime matrix)

---

## Style Rules

- All pattern detection rules use precise numeric thresholds (`body ≤ 30% of range`) — no vague language
- `prices-data.js` and `analysis-data.js` follow `window.VARIABLE = {...}` pattern (same as STOCKSMain project)
- Update `CHANGELOG.md` whenever any file is meaningfully changed
- Dark/light theme toggle is global — all pages (index.html, encyclopedia.html) must honour it
