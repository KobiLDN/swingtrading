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
Waiting on: Desk card #12.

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

---

## Done

### #11 — Trader profiles from the Bloomberg Billionaires shortlist (GH #2)

Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section 2026-11-29 (local session, Claude Sonnet 4.6). CZ, Son and Schwarzman remain candidates for a future pass.

---

### #14 — Analysis workflow crashed on empty OpenRouter response (GH #5)

**What happened:** `deepseek/deepseek-v4-flash` is a reasoning model and sometimes spent the whole token budget thinking, returning empty content. Fixed in stages: null-content guard (2026-07-20), larger `max_tokens` (2026-08-05), reasoning cap (2026-08-18, ignored by some providers), then reasoning switched off with one retry (2026-10-30; reached main 2026-11-29 as `ffefc2b`).
