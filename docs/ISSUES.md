# ISSUES.md

Issues for the SwingTrading project. Logged when you say "add issue".
Nothing is built until you OK it (on the Decision Desk or in chat: "go ahead", "fix it", "do it now").
Numbers are shared with `docs/DECISIONS.md` and never reused. "GH #n" is the old GitHub issue the item came from
(GitHub Issues is no longer the tracker; this file and the Desk are).

---

## Open

### #12 — Forward-test predictions instead of backtests (GH #3)

Your words: make a prediction, then see tomorrow how close the AI was, based on current events impacting price.
Sketch: store each day's BUY/SELL/WAIT call with its levels, score it against the next day's candle, show a running hit-rate. The "current events" part would feed the news headlines into the prompt.
**Built on dev 2026-11-30** (Kobi: "A — go ahead"). Daily job step + dashboard card + a backfill of 577 real past calls from git history. Waiting for Kobi's test and OK for main (Desk test card).

### #13 — Track Trump posts that move markets (GH #4)

Your questions: do we track it every hour, and is it on his social platform or in the media?
Facts: a GitHub Actions schedule can run hourly. His own posts are on Truth Social, which has no official public API; unofficial scrapers are fragile. Media coverage via RSS is the dependable route.
Waiting on: Desk card #13.

### #15 — Daily green/red calendar heatmap per asset (GH #6)

GitHub-contributions-style grid of up/down days per asset, shaded by move size in ATR units, with a stats strip (win rate, streaks, best/worst day). Needs `update_prices.py` `outputsize` 200 → 260 for a full year. Full spec is in GitHub issue #6.
Waiting on: Desk card #15.

### #16 — Unusual options activity tracker

From the Reddit thread about a claimed $3.4M NVDA call. Public data shows size, strike and premium but never the buyer, and the thread's own maths disputes the claim. Sketch: a daily `update_options.py` that scans option chains for SPY, USO and SLV and flags strikes where volume is more than 3x open interest with large premium. End-of-day only, and covers our assets, not NVDA.
Waiting on: Desk card #16.

### #18 — Back-test last year: best times to buy and sell, and what news caused them

Kobi's ask (2026-11-30): back-test with last year's data. What was the best time to buy and the best time to sell, and cross-reference with the news to see what caused each up or down move?
Note: #12 was logged as "forward-test instead of backtests". This is a deliberate change of direction, so both can exist: forward-testing judges the AI going forward, this looks back over a year.
What exists: `Trading/backtest.py` and `Trading/backtesting.md` (GBP/USD, 730 days, tests candlestick patterns by regime). They don't pick buy/sell points or look at news.
Points to settle before building:
- **"Time" means date, not hour.** Everything we store is daily candles. Hours need intraday data from Twelve Data, which I haven't checked against the free tier limits.
- **Best buy/sell in hindsight is just the lows and highs.** More useful: mark each asset's real turning points with a stated rule (for example a reversal of at least 2 ATR), then measure how early or late the dashboard's own signals (score of 5 or more, patterns) were against them.
- **Historical news is the hard part.** Yahoo Finance RSS only returns recent headlines, the Alpha Vantage key is gone, and the Forex Factory feed only covers this and next week. A year-back source would need researching (central-bank and data-release dates, a news archive). I haven't verified any candidate's coverage or limits.
- **News shows what coincided, not what caused.** Each explanation should cite the actual headlines. An AI summary written without citations would be guesswork.
- **Data length.** The price fetch holds 200 days (about 9.5 months). A year needs 260 or more (same change as #15).
- The cloud session's network blocks most sites, so news research may need the local session or an allowed host.
Sketch: phase 1, prices only (turning points and signal timing, all six assets). Phase 2, news around each turning point with cited headlines.
Waiting on: Desk card #18.

### #19 — Gold news card is empty (Yahoo returns no headlines for XAUUSD=X)

Found 2026-11-30 in the first USD/JPY run: `update_news.py` fetched 8 headlines for six assets and **0 for gold** (`XAUUSD=X`). `news-data.js` shows `xauusd: 0`. `Trading/AGENTS.md` lists gold's ticker as `GC=F` (gold futures), which may work; not tested.
Fix sketch: try `GC=F` and check it returns headlines; keep `XAUUSD=X` only if it ever does.
Waiting on: Desk card #19.

### #20 — Twelve Data per-minute limit has no headroom after adding USD/JPY

`update-prices.yml` makes 7 price fetches plus one calendar call a minute apart or less, which is 8 calls. I believe the free plan allows 8 per minute (not checked against Twelve Data's current terms), so a re-run or one extra call would be refused and that asset skipped by the workflow's "|| echo skipping" fallback.
Fix sketch: add a short pause part-way through the fetch steps, and drop the dead calendar call (#21), which frees one call.
Waiting on: Desk card #20.

### #21 — Calendar: the Twelve Data source always fails, and a log message is stale

Every run logs `Twelve Data fetch failed: 404` for `/economic_calendar` (seen in July and again 2026-11-30), so the second source never adds anything; Forex Factory supplies every event. Also the same run prints "Forex Factory: 4 high-impact USD/GBP/EUR events" although JPY is now kept. Separately the Forex Factory `ff_calendar_nextweek.json` was a 404 on Monday, so only the current week shows.
Fix sketch: remove the dead Twelve Data call (saves a call, see #20), update the message, and confirm when next week's file appears.
Waiting on: Desk card #21.

### #22 — Traders and Encyclopedia have no section menu on a phone

Below 780px their left section menus are hidden (unchanged by the mobile pass). Traders is 14 long profiles; Encyclopedia has 15 sections (it does have a search box).
Fix sketch: a "Jump to" dropdown at the top of each page on small screens.
Waiting on: Desk card #22.

### #23 — Old GitHub issues #2–#6 are still open

They were migrated to this file (#11–#15) and GitHub Issues is no longer the tracker, but the originals are still open on GitHub (#5, the fixed AI-response bug, is open too). This is housekeeping outside the repo files.
Fix sketch: close them with a one-line comment pointing here.
Waiting on: Desk card #23.

### #24 — The economic calendar stretches the page sideways on phones (live on main)

Found 2026-11-30 while testing #12. At 375px and 414px wide the calendar card is 413px with a 383px table that cannot wrap, so the whole page becomes 425px wide and scrolls sideways. Hide the calendar and the page fits exactly. It appears whenever the calendar has events (3 this week), so it is live on main now.
My #6 phone audits missed it: with the chart library blocked in my test browser, the page code stopped before it drew the calendar. I only caught it once I stubbed the chart library out.
Fix sketch: let the calendar table scroll inside its card, and make every card in the page column allowed to shrink (`.container > *`).
Waiting on: Desk card #24.

### #25 — Forex and gold price data includes Saturday and Sunday candles

Found 2026-11-30. Of the 100 stored candles, GBP/USD, EUR/USD and USD/JPY have 29 weekend candles each, gold has 14, silver, SPX and oil have none. They are real-looking candles, not flat copies, but quieter (Saturday 28 Nov range 0.0017 vs Friday 0.0046). Real forex markets are closed at weekends, so check whether the data source is meant to return them.
Effect: ATR, RSI, the EMAs and the pattern detectors all run over these candles, so their periods cover fewer real trading days and ATR is pulled down. The forward test (#12) just counts candles as the dashboard does, so its "5 days" for forex are 5 calendar days.
Fix sketch: confirm against the source, then drop Saturday and Sunday candles in `update_prices.py` before computing indicators. That changes every forex and gold indicator and signal score, so it needs your OK first.
Waiting on: Desk card #25.

---

## Done

### #11 — Trader profiles from the Bloomberg Billionaires shortlist (GH #2)

Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section 2026-11-29 (local session, Claude Sonnet 4.6). CZ, Son and Schwarzman remain candidates for a future pass.

---

### #14 — Analysis workflow crashed on empty OpenRouter response (GH #5)

**What happened:** `deepseek/deepseek-v4-flash` is a reasoning model and sometimes spent the whole token budget thinking, returning empty content. Fixed in stages: null-content guard (2026-07-20), larger `max_tokens` (2026-08-05), reasoning cap (2026-08-18, ignored by some providers), then reasoning switched off with one retry (2026-10-30; reached main 2026-11-29 as `ffefc2b`).
