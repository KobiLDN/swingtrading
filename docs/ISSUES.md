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
**Built on dev 2026-11-30** (Kobi: "A — media headlines mentioning him, in the daily news run"). `update_news.py` collects headlines with "Trump" from every feed it reads plus three broad feeds, kept 14 days; new dashboard card. Runs once a day with the news, not hourly. Waiting for Kobi's test and OK for main (Desk test card).

### #15 — Daily green/red calendar heatmap per asset (GH #6)

GitHub-contributions-style grid of up/down days per asset, shaded by move size in ATR units, with a stats strip (win rate, streaks, best/worst day). Needs `update_prices.py` `outputsize` 200 → 260 for a full year. Full spec is in GitHub issue #6.
**Built on dev 2026-11-30** (Kobi: "A — go ahead, build the heatmap"). Card below News Sentiment; `outputsize` went to 400, not 260, because forex/gold data include weekend candles (#25), which the heatmap skips. Waiting for Kobi's test and OK for main (Desk test card).

### #16 — Unusual options activity tracker

From the Reddit thread about a claimed $3.4M NVDA call. Public data shows size, strike and premium but never the buyer, and the thread's own maths disputes the claim. Sketch: a daily `update_options.py` that scans option chains for SPY, USO and SLV and flags strikes where volume is more than 3x open interest with large premium. End-of-day only, and covers our assets, not NVDA.
**Built on dev 2026-11-30** (Kobi: "A — small first version on SPY, USO, SLV"). `update_options.py` (CBOE free delayed data, in the price job) + a card on SPX/Oil/Silver; 13 tests. The CBOE format is unverified live (no network from the cloud session). Waiting for Kobi's test and OK for main (Desk test card).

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

### #26 — Next week's economic calendar never loads

Found 2026-11-30 while checking #21. `ff_calendar_nextweek.json` returned 404 on every Update Prices run checked: all 11 weekday runs 16–30 Nov (Monday to Friday alike), and sampled runs on 22 Sep, 13 Oct and 3 Nov. So it is not "published later in the week"; that address no longer serves a file. The calendar only ever shows this week, so on a Friday it shows nothing ahead.
Options: accept this week only (and say so on the card), or look for another free source for next week's events (not researched; the cloud session's network blocks most sites).
Waiting on: Desk card #26.

### #25 — Forex and gold price data includes Saturday and Sunday candles

Found 2026-11-30. Of the 100 stored candles, GBP/USD, EUR/USD and USD/JPY have 29 weekend candles each, gold has 14, silver, SPX and oil have none. They are real-looking candles, not flat copies, but quieter (Saturday 28 Nov range 0.0017 vs Friday 0.0046). Real forex markets are closed at weekends, so check whether the data source is meant to return them.
Effect: ATR, RSI, the EMAs and the pattern detectors all run over these candles, so their periods cover fewer real trading days and ATR is pulled down. The forward test (#12) just counts candles as the dashboard does, so its "5 days" for forex are 5 calendar days.
Fix sketch: confirm against the source, then drop Saturday and Sunday candles in `update_prices.py` before computing indicators. That changes every forex and gold indicator and signal score, so it needs your OK first.
Waiting on: Desk card #25.

---

## Done

### #22 — Traders and Encyclopedia had no section menu on a phone (fixed on dev)

Below 780px their side menus are hidden.
**What happened (2026-11-30, Kobi: "A — add a Jump-to dropdown on phones"):** a "Jump to" dropdown at the top on small screens, built from each page's own side menu by `Trading/jump-to.js` (styles in `styles/site.css`), pinned under the header and following the scroll. All 29 sections tested at 375px, light and dark. On dev; needs Kobi's OK for main.

### #27 — Scheduled jobs started 7–11 hours late (changed on dev, not yet seen live)

Every scheduled run 13–27 Nov started between 13:09 and 17:56 UTC instead of 06:00/06:10, and the analysis only ran after the prices because GitHub happened to start it later.
**What happened (2026-11-30, Kobi: "A — chain analysis after prices and move off the hour"):** Generate AI Analysis now starts when Update Prices finishes (`workflow_run`, skipped if prices failed); Update Prices moved to 05:37 UTC. Page/doc text no longer promises 06:00/06:10. Workflow files checked; the chain only works from main, so it is unproven until then, and GitHub may still start the 05:37 run late. On dev; needs Kobi's OK for main.

### #28 — Calendar times were New York time but labelled UTC (fixed on dev)

Forex Factory gives New York times; `update_calendar.py` kept the clock time, so NFP showed as 08:30 "UTC" (really 13:30) and evening New York events landed on the wrong day. The gold note also said NFP is at 08:30 UTC.
**What happened (2026-11-30, Kobi: "A — convert calendar times to UTC"):** times converted to UTC before saving (date, time and the today/past flags); gold note corrected. Tested with the feed mocked (winter, summer, a cross-midnight event, a UK event). The saved calendar file keeps the old times until the next live price run. On dev; needs Kobi's OK for main.

### #21 — Calendar log messages were out of date

The log said "USD/GBP/EUR" though JPY is kept, and "next 7 days" though the window is this week and next. (The dead Twelve Data call it also covered went with #20.)
**What happened (2026-11-30, Kobi: "A — fix the messages and watch for next week's file"):** messages fixed in `update_calendar.py`; the card title and copy-prompt heading on the dashboard no longer say "next 7 days". The next-week check found that file 404s on every run (logged as #26); also found #27 (late schedules) and #28 (time zone). On dev; needs Kobi's OK for main.

### #19 — Gold news card was empty (fixed on dev, not yet seen live)

`news-data.js` had 0 gold headlines on every saved run (10 Nov to 30 Nov 2026) with ticker `XAUUSD=X`, although `Trading/AGENTS.md` already said `GC=F`.
**What happened (2026-11-30, Kobi: "A — try GC=F for gold news"):** `update_news.py` now asks for `GC=F`, and falls back to `GLD` (gold ETF) if that returns nothing. Tested with the fetch mocked (all three paths). Not tested against Yahoo, which the cloud sandbox can't reach: check the gold news card after the first live run. On dev; needs Kobi's OK for main.

### #20 — Twelve Data per-minute limit had no headroom after adding USD/JPY (fixed on dev)

`update-prices.yml` made 7 price fetches plus one calendar call within about a minute: 8 calls against what I believe is the free plan's 8 a minute (not checked against Twelve Data's current terms).
**What happened (2026-11-30, Kobi: "A — add a short pause and drop the dead calendar call"):** a 65-second pause step after the fourth price fetch (calls now go 4, then 3), and `update_calendar.py` no longer calls Twelve Data (its `/economic_calendar` returned 404 on every run), so the calendar step no longer gets the API key. Tested: workflow parses; the calendar script with Forex Factory mocked made only the Forex Factory requests and wrote a valid file. Not yet seen in a live run. On dev; needs Kobi's OK for main.

### #24 — Economic calendar stretched the page sideways on phones (fixed on dev)

Found 2026-11-30 while testing #12: at 375–414px the calendar's 383px table forced the page to 425px wide whenever the calendar had events, so it was live on main. Missed in the #6 audits because the chart library was blocked in the test browser and the page never drew the calendar.
**What happened (Kobi: "A — fix it"):** `index.html` now lets every card in the page column shrink to the screen (`.container > * { min-width: 0 }`; grid items default to their content width) and the calendar table scrolls inside its box. Tested with the chart library loaded (stubbed): the page is exactly screen-width at 375px and 414px with the calendar showing, the 383px table scrolls inside a 321px box, all four pages pass at 375px and 768px, and the forecast card's figures still match. The audit harness now always loads the chart stub. On dev; needs Kobi's OK for main (it is a live bug).
(This entry and #25 were accidentally deleted in the #23 docs commit `6c86258` and restored here.)

### #23 — Old GitHub issues #2–#6 closed

**What happened (2026-11-30, Kobi: "A — close them with a pointer comment"):** each of GitHub issues #2–#6 got a comment pointing to its new number here (#11–#15) and its status, then was closed. #5 (the fixed AI-response bug) closed as completed; the other four, which live on in this file, closed as "not planned" with the comment saying "moved, not abandoned" (GitHub has no "moved" reason). Checked afterwards: all five closed, 0 open issues on the repository.

### #11 — Trader profiles from the Bloomberg Billionaires shortlist (GH #2)

Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section 2026-11-29 (local session, Claude Sonnet 4.6). CZ, Son and Schwarzman remain candidates for a future pass.

---

### #14 — Analysis workflow crashed on empty OpenRouter response (GH #5)

**What happened:** `deepseek/deepseek-v4-flash` is a reasoning model and sometimes spent the whole token budget thinking, returning empty content. Fixed in stages: null-content guard (2026-07-20), larger `max_tokens` (2026-08-05), reasoning cap (2026-08-18, ignored by some providers), then reasoning switched off with one retry (2026-10-30; reached main 2026-11-29 as `ffefc2b`).
