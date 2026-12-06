# DECISIONS.md

Numbered decisions for the SwingTrading project. Numbers are never reused or renumbered.
Open decisions have options and a recommendation. Done decisions record the answer in your words.

---

## Open

### #32 — Futures scope: which contracts and tools to add? (2026-12-06)

**Context:** Expanding SwingTrading from swing/FX into general trading (Swing + Futures + Options). Today SPX, Oil, and Silver use ETF proxies (`SPY`, `USO`, `SLV`) with daily candles and no futures contract specs.

**Options:**
- A: Core micro/mini futures toolkit (`ES`/`MES`, `NQ`/`MNQ`, `GC`/`MGC`, `CL`/`MCL`, `6E`/`6B`) — contract specs, tick value & contract-size risk calculator, session highs/lows (Asia/London/NY), and COT positioning (recommended)
- B: Keep existing 7 macro assets as swing setups and just add a Futures risk/tick-size calculator + Futures encyclopedia section first
- C: Custom contract list (specify in Other / chat)

---

### #33 — Options scope: what tools beyond unusual volume prints? (2026-12-06)

**Context:** `update_options.py` currently pulls CBOE free delayed quotes for `SPY`, `USO`, and `SLV` and lists unusual volume/OI prints (>7 DTE).

**Options:**
- A: Full options toolkit on core ETFs (`SPY`, `QQQ`, `IWM`, `GLD`, `USO`, `SLV`) — IV Rank / expected move, key OI/gamma strike walls, strategy payoff & risk calculator (vertical spreads, credit spreads, iron condors, covered calls), and options fields in Trade Log (strike, expiry, DTE, premium) (recommended)
- B: Expand unusual-activity scanner to more tickers (`QQQ`, `IWM`, `GLD` + top stocks) plus a strategy payoff/risk calculator only
- C: Keep options lightweight (just add `QQQ` / `IWM` to the existing CBOE scanner and options fields to Trade Log)

---

### #34 — Timeframe & data update cadence across Swing, Futures & Options (2026-12-06)

**Context:** Today the site fetches daily candles once per weekday (`05:37 UTC`) via GitHub Actions — ideal for Swing and multi-day Options, slower for intraday Futures.

**Options:**
- A: End-of-day + key session-open refreshes (e.g. London open `07:30 UTC` + NY open `13:30 UTC` + close `21:30 UTC` via GitHub Actions, still 100% free) — covers Swing, multi-day Options, and session levels for Futures (recommended)
- B: Keep single daily update (`05:37 UTC`) — strictly swing / multi-day across all three styles
- C: Intraday 1H/4H updates for Futures (needs checking free API rate limits first)

---

### #35 — Site structure, rebrand & `default-documentation` standard (2026-12-06)

**Context:** `index.html` is already 108 KB as a single file, and the repo still uses an older Claude-only doc/branch layout (`CLAUDE.md`, `HANDOFF.md`, `Trading/AGENTS.md`, old Claude artifact link on Desk).

**Options:**
- A: Split into clean pages (**Hub · Swing · Futures · Options · Trade Log · Encyclopedia**), rebrand UI to a general Trading Hub (keeping the `swingtrading` repo URL so links don't break), and apply the `default-documentation` standard (`AGENTS.md`, `docs/`, repo-hosted Desk + System Atlas) first (recommended)
- B: Add Futures & Options tabs inside the existing `index.html` without splitting pages yet, and apply `default-documentation`
- C: Rebrand + rename the GitHub repo too (will change live URLs)

---

## Done

### #17 — Remaining baseline and doc-drift fixes

**Answer:** "B — everything except LICENSE" (Decision Desk, 2026-11-29)
**What happened:** `VERSION` file added (`0.8.0`); `Trading/CHANGELOG.md` converted from table rows to Keep a Changelog headings (8 versions `0.1.0`–`0.8.0` + `[Unreleased]`); `README.md` Troubleshooting section added (8-row table); `Trading/AGENTS.md` refreshed from 3-asset/GBP-only/Twelve-Data-calendar to 6-asset/multi-currency/Forex-Factory-primary. `LICENSE` added — "All Rights Reserved (KobiLDN)" (Kobi chose this after session explained MIT vs Apache vs GPL; "this code is mine, they can't use it or sell it"). All items on dev branch 2026-11-29. On main 2026-11-29 (`7b57979`).

---

### #10 — Retire the yfinance fallback

**Answer:** "A — retire it, Yahoo RSS replaced it" (Decision Desk, 2026-11-30)
**What happened:** retired. It was only a backlog idea (a fallback for when Alpha Vantage rate-limited the news feed), so there was no code to remove; no file other than this log, the handoff and the Desk mentioned it. News runs on Yahoo Finance RSS with no key. If Yahoo RSS ever has gaps (gold currently returns none, see #19) the fix is to change the ticker, not to add a second library.

---

### #9 — USD/JPY expansion

**Answer:** "A — add USD/JPY as asset 7" (Decision Desk, 2026-11-30)
**What happened:** built on the dev branch by the cloud session. Config in `update_prices.py` (3 decimals, pip = 0.01, `pip_value` computed as 0.01 / price because the quote currency is JPY), `generate_analysis.py`, `update_news.py` (Yahoo ticker `JPY=X`), both workflows, dashboard pill, "about this asset" card and a JPY-specific calendar explainer. Also: calendar now includes JPY events (BoJ), and the position calculator's "£ account" option now converts with the GBP/USD price instead of the current asset's price (it was wrong for every non-GBP asset). Tested with synthetic candles through the real `update_prices.py` and the dashboard at 375px. Kobi tested it on dev ("all fine"); merged to main 2026-11-30 (`2760051`). First live run the same morning: Twelve Data accepted `USD/JPY` (200 candles), analysis produced (BUY, medium), Yahoo `JPY=X` returned 8 headlines. Not yet seen on real data: a JPY event in the calendar (none in this week's feed).

---

### #8 — Encyclopedia sections 12–15

**Answer:** "A — go ahead, review and publish sections 12–15" (Decision Desk, 2026-11-29)
**What happened:** Sections 12–15 were already committed to `encyclopedia.html` from a prior local session — Loss Recovery Protocol, Position Sizing Methods, Trading Efficiency, and Trader Quotes & Principles. All four sections have sidebar nav links and are included in the scroll-spy `ids` array. Reviewed and confirmed complete. Already live on main.

---

### #7 — Trade log UI

**Answer:** "A — dedicated trade log page at /Trading/trade-log.html" (Decision Desk, 2026-11-29)
**What happened:** built on the dev branch. The cloud and local sessions both built the page from the same Desk answer; the cloud version was kept because it reads `Trading/trade_log.md` in the browser (the local draft was static HTML). `Trading/trade-log.html` shows at-a-glance stats, active and closed trades, monthly summary, setup and outcome keys and the logging rules, with an empty state while nothing is logged. "Trade Log" link added to the header on all four pages. Tested: "all fine" (Decision Desk, 2026-11-29). On main.

---

### #6 — Mobile responsive pass

**Answer:** "A — go ahead with mobile pass next session" (Decision Desk, 2026-11-29)
**What happened:** approved for next session, then Kobi sent a second Desk answer, "start the mobile responsive pass", so it was built on the dev branch the same day (see CHANGELOG 2026-11-29). Waiting for Kobi to try it on a phone, then OK for main.

---

### #5 — Dev-first branch workflow

**Answer:** "rewrite BRANCHES.md with strict rules" (cloud session, 2026-07-03)
**What happened:** BRANCHES.md rewritten with two strict rules: all work to `claude/friendly-dijkstra-lBUrd` first; never push main without asking Kobi. Same rules added to AGENTS.md. CLAUDE.md now auto-loads these at every session start.

---

### #4 — Yahoo Finance RSS for news

**Answer:** "don't revert to Alpha Vantage" (cloud session, 2026-07-20)
**What happened:** `update_news.py` rewritten to use Yahoo Finance RSS. No API key required. Asset ticker map: GBP/USD→GBPUSD=X, EUR/USD→EURUSD=X, XAU/USD→GC=F, Silver→SLV, SPX→SPY, WTI→USO. Alpha Vantage key was revoked/rate-limited.

---

### #3 — SLV as Silver proxy

**Answer:** "fix Silver" (cloud session, 2026-07-03)
**What happened:** Switched from XAG/USD (404 on Twelve Data free tier) to SLV (iShares Silver Trust ETF). Same pattern as USO and SPY proxies.

---

### #2 — USO as WTI proxy

**Answer:** "add Oil" (cloud session, 2026-07-02)
**What happened:** USOIL and WTI/USD both 404 on Twelve Data free tier. Switched to USO (United States Oil Fund ETF proxy).

---

### #1 — SPY as SPX proxy

**Answer:** "add SPX" (local session, 2026-06-06)
**What happened:** SPX500USD not on Twelve Data free tier. Switched to SPY (S&P 500 ETF). 99.9%+ correlation, free tier supported.
