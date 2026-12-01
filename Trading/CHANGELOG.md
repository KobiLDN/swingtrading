# Changelog

All notable changes to this project are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
Attribution is noted inline as *(session, model, date if different from the section date)*.

---

## [Unreleased]

### Fixed
- **Same-day SPY options crowd the list (#30)** — `update_options.py` now skips contracts where `expiry ≤ today + 7 calendar days`. Constant `EXPIRY_SKIP_DAYS = 7`; exposed in the `rule` block of `options-data.js`. 15/15 tests pass (2 new: within-7-days skipped, 8-days-out kept). Will take effect on the next live Update Prices run. *(local session, Claude Sonnet 4.6, 2026-12-01)*
  `update_options.py`, `Trading/test_options.py`

### Research
- **Back-test phase 2: news annotation script (#18)** — `Trading/backtest_news.py` queries The Guardian API (business section) for each of the 44 turning points from phase 1, in a 7-day-before to 3-day-after window, using asset-specific keyword queries. Writes `Trading/backtest-news.md`. Requires `GUARDIAN_API_KEY` in `.env` (free: open-platform.theguardian.com/access/). Guardian only: NY Times closed new developer registrations (seen 1 Dec 2026), so there is no NYT key; the NYT code runs only if `NYT_API_KEY` is ever set (#31). Prior to this: surveyed 8 candidates — GDELT, NewsAPI, Polygon, Tiingo, FMP all ruled out or unconfirmed; Guardian + NYT chosen (year+ history, free, keyword+date search). *(local session, Claude Sonnet 4.6, 2026-12-01)*
  `Trading/backtest_news.py`

### Added
- **Back-test phase 1: turning points and signal timing (#18)** — `Trading/backtest_turns.py` rebuilds each asset's daily candles from every committed price file (Feb–Nov 2026 for most, Aug–Nov for USD/JPY; weekends dropped), marks turning points (a low once price rose 3× ATR above it, a high once it fell 3× ATR below), recomputes the dashboard's own score for every day using only the candles known that day, and checks whether a WATCH-or-better signal in the right direction started from 10 trading days before to 5 after each turn. It also works out what the same signals would "catch" if moved to random days (500 tries). Output: `Trading/backtest-turns.md`. Result: 35 of 44 turns had a matching signal nearby (80%), but random dates catch about 69%, so on this data the score doesn't clearly see turns coming; 96 of 158 signals had no turn of their direction nearby. Oil was the best case (9 of 11 vs 63% by chance). Checked: turns alternate, each turn price is the real extreme between turns and every swing is at least 3× ATR; indicators on any day equal those computed from that day's candles alone (no look-ahead). Prices only; news is phase 2 *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `Trading/backtest_turns.py`, `Trading/backtest-turns.md`
- **"Jump to" dropdown on phones for Traders and Encyclopedia (#22)** — below 780px, where their side menus are hidden, a dropdown at the top lists the same sections (Traders grouped Quant / Macro / Technical / Value / Trend). It is built from each page's side menu by one shared script, `Trading/jump-to.js`, so it can't drift from the menu, and its styles are in `styles/site.css`. It stays pinned under the header (and under the Encyclopedia's search bar), and follows the section you're reading as you scroll. Tested at 375px in light and dark: all 14 Traders and 15 Encyclopedia sections land 8px below the dropdown and stay selected; the placeholder returns at the top; hidden at 1280px; no page overflow or script errors. Not tested on a real phone *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `Trading/jump-to.js`, `styles/site.css`, `Trading/traders.html`, `Trading/encyclopedia.html`
- **Unusual options activity, first version (#16)** — new `update_options.py`, run in the morning price job (no Twelve Data call), reads CBOE's free delayed option chains for SPY, USO and SLV and flags contracts where the previous session's volume was over 3× open interest (or open interest was 0), at least 500 contracts and at least $1M premium for SPY / $100k for USO and SLV. Writes `options-data.js` (placeholder committed); a new card, shown only on SPX, Oil and Silver, lists the top 10 by premium with expiry, call/put, strike, volume, open interest, ratio, price and premium, plus a note that it shows size, not who traded or whether they bought or sold. `Trading/test_options.py`: 13 hand-worked tests of the rules (all pass). Tested with CBOE mocked (SPY and USO chains, SLV failing): file written, card right on SPX, failure message on Silver, hidden on GBP/USD and with the placeholder, no script errors or page overflow at 375px and 1280px. Not tested: CBOE itself. The cloud sandbox can't reach it, and running a probe on GitHub's servers instead was refused by a safety check, so the field names (`data.options[].option/volume/open_interest/last_trade_price/bid/ask/iv`, `data.current_price`, `timestamp`) are from my knowledge of that feed, not a live check; if they differ, the first run shows "could not fetch" or 0 flagged *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_options.py`, `options-data.js`, `Trading/test_options.py`, `.github/workflows/update-prices.yml`, `index.html`, `Trading/AGENTS.md`, `Trading/FEATURES.md`
- **Headlines mentioning Trump (#13)** — `update_news.py` now checks every headline in every feed it reads (all items, not only the 8 shown per asset), plus S&P 500 (`^GSPC`), dollar index (`DX-Y.NYB`) and oil futures (`CL=F`) feeds read only for this, for the whole word "Trump" in the title or summary. Matches are kept for 14 days (merged with the previous run, one entry per story with every feed that carried it), newest first, at most 20, as `trump` in `news-data.js`. New dashboard card below News Sentiment, the same for every asset, with clickable headlines and feed tags; says so when there are none. Media coverage only: his own Truth Social posts have no official API. Evidence for the extra coverage: in the saved files, the 8-per-asset headlines mentioned him 0–3 times a day since late September and not at all 16–30 Nov. Tested with Yahoo mocked over two days: a mention past the 8 shown is caught, the same story from two feeds is listed once with both tags, a mention only in the summary is caught, "Trumpeter" is not, a four-week-old story is dropped, day two keeps day one's stories, each asset still shows 8 headlines, gold's `GLD` fallback still works; dashboard at 375px and 1280px with no script errors or page overflow. Not tested: Yahoo itself (the cloud sandbox can't reach it), including whether the three extra feeds return anything *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_news.py`, `index.html`, `Trading/AGENTS.md`, `Trading/FEATURES.md`
- **Up/down-day heatmap (#15)** — new dashboard card below News Sentiment, following the asset pill: one square per weekday, green if it closed above the previous weekday's close and red if below, shaded by the move in units of the previous day's ATR (pale under 0.3×, mid 0.3–1×, solid over 1×). Tap or hover a square for date, close, move in pips/points and %, and the ATR multiple. Stats underneath: % of up days, current run, longest up and down runs, best and worst day, average up day vs average down day, and a note that it shows what happened, not a pattern to trade. Saturday/Sunday candles in the forex/gold data are skipped (Monday is compared with Friday, see #25). `update_prices.py` now fetches 400 candles instead of 200 (a year of weekdays for forex needs about 380 because of the weekend candles) and writes a `history` list of `[date, close, atr]` for the last 366 days; until the next price run the card uses the 100 chart candles. Side effect: EMA(200) now has a proper warm-up, so trend labels may differ slightly from before. Tested: synthetic run of the real `update_prices.py` (367 history rows, no missing ATR); dashboard at 375px and 1280px with real data (70 GBP/USD days) and a synthetic year (260 days, 12 months), no page overflow on any of the four pages, no script errors; GBP/USD's figures match an independent Python recount (30 up, 40 down, best +0.69% on 9 Nov, worst −0.81% on 6 Nov, average up/down +0.25%/−0.29%). Not tested: a real phone, and a live price run with 400 candles *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_prices.py`, `index.html`, `Trading/AGENTS.md`, `Trading/FEATURES.md`, `README.md`
- **Forward test (#12)** — `update_forecasts.py` (runs in `generate-analysis.yml` after the analysis and news steps) saves each day's AI call and scores it 1 and 5 daily candles later against the price the AI was shown: direction right, target-1-or-stop first (a candle touching both counts as the stop), and for WAIT how often price still moved over 1 ATR. Writes `forecast-data.js`; dashboard "Forward test" card below the AI Analysis card (per asset, plus all assets together, last 10 BUY/SELL calls, small-sample and coin-flip warnings). `Trading/backfill_forecasts.py` rebuilt 577 real past calls from git history (full clone needed) with candles reassembled from the committed price files; `Trading/test_forecasts.py` has 17 hand-worked scoring tests. Result so far: 94 of 164 BUY/SELL calls right next day (57%), 101 of 161 after 5 days (63%); WAIT on 71% of days. Verified: every asset's displayed figures equal an independent Python recalculation at 375px and 1280px; one past call re-derived from raw git data; the "next day" path simulated (new call added, yesterday scored, repeat run identical). Not verified: a real phone, and the first live workflow run *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `update_forecasts.py`, `forecast-data.js`, `Trading/backfill_forecasts.py`, `Trading/test_forecasts.py`, `.github/workflows/generate-analysis.yml`, `index.html`, `Trading/AGENTS.md`
- **USD/JPY as the 7th asset (#9)** — `update_prices.py` config (3 decimals, 100 pips per yen, `pip_value` computed as 0.01 / price because the quote currency is JPY); `generate_analysis.py` slug; `update_news.py` ticker `JPY=X`; fetch and analyse steps in both workflows; placeholder `prices-data-usdjpy.js` and `analysis-data-usdjpy.js`; dashboard pill, "about this asset" card (Gopher, yield gap, BoJ, intervention risk) and a USD/JPY calendar explainer; `update_calendar.py` now also keeps high-impact JPY events and the table has a JPY badge. Tested by running the real `update_prices.py` on synthetic candles (ATR 1.09 yen shown as 109 pips, `pip_value` x price = 0.01) and the dashboard at 375px (pill switch, calculator 33,674 units for $100 risk and a 50-pip stop matched hand calculation). Merged to main and run live 2026-11-30: Twelve Data free tier accepted `USD/JPY` (200 candles, last price 159.649), the analysis step produced a BUY (medium, R/R 1.85), Yahoo `JPY=X` returned 8 headlines. Still unseen on real data: a JPY event in the calendar (none in that week's feed). Also noticed, not caused by this change: gold (`XAUUSD=X`) returned 0 Yahoo headlines that day *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `update_prices.py`, `generate_analysis.py`, `update_news.py`, `update_calendar.py`, `.github/workflows/*.yml`, `index.html`, `prices-data-usdjpy.js`, `analysis-data-usdjpy.js`

### Fixed
- **Options download refused by CBOE (#29)** — the first live run got 403 Forbidden for SPY, USO and SLV after CBOE redirected to `cdn-api.cboe.com`. `update_options.py` now asks the way CBOE's own page does (ordinary browser User-Agent, JSON Accept, `cboe.com` Referer and Origin), tries `cdn-api.cboe.com` then `cdn.cboe.com`, and logs each refusal. Checked with fake responses (fallback works, both-refused raises cleanly) and the 13 option tests. Live test after Kobi's "push" (1 Dec): CBOE accepted it, SPY 12,486 contracts / 82 flagged, USO 5,782 / 1, SLV 4,978 / 5; the data format assumed in #16 was right. Found: same-day SPY contracts dominate the list (#30) *(cloud session, Claude Opus 5.5, 2026-12-01)*
  `update_options.py`
- **Weekend candles dropped from forex and gold data (#25)** — Twelve Data returns a Saturday and a Sunday candle every weekend for GBP/USD, EUR/USD and USD/JPY (29 of the last 100 stored candles) and on some weekends for gold (14 of 100); silver, SPX and oil have none. Spot FX and gold don't trade from Friday night to about 22:00 UTC Sunday, and these candles are quiet (GBP/USD's median Saturday range is 19 pips against about 60 on weekdays), so they pulled ATR down and made every "14-day" indicator cover only 10 real trading days. `update_prices.py` now drops Saturday/Sunday candles straight after the fetch, before any indicator. Effect measured on the stored 100 candles: ATR up 15–35% (GBP/USD 56 → 72 pips, EUR/USD 54 → 63, USD/JPY 63 → 81, gold $75 → $101), RSI within 2 points, so suggested stops, calculator sizing and signal scores change for those four assets on the first run. The "with weekends" recalculation matched the stored ATR and RSI, a check on the method. Synthetic run: 114 weekend candles dropped from 400, 286 left, heatmap history still a full year; SPY unaffected. Forward-test calls already scored keep their old calendar-day scoring; the card's note says so. The stored price files keep weekend candles until the next live price run *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_prices.py`, `index.html`, `Trading/AGENTS.md`
- **Calendar now says it covers this week only (#26)** — Forex Factory's next-week file has been missing on every run since at least 22 Sep, so the calendar only ever had this week. Kobi chose to accept that: the card title is now "High-Impact Events This Week", the footer says next week's list isn't published by our free source, and the empty message says "No high-impact events this week". The script still asks for next week's file, so it would be picked up if it ever returns. Checked at 375px and 1280px on two assets, no script errors or overflow *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `index.html`, `Trading/AGENTS.md`
- **Daily jobs ran hours late and only in the right order by luck (#27)** — every scheduled run 13–27 Nov started 7–11 hours after its 06:00/06:10 UTC slot, and the analysis only read that day's prices because GitHub happened to start it later than the price job. Now Generate AI Analysis has no clock of its own: it starts when Update Prices finishes (`workflow_run`), and skips if the price job failed rather than analysing stale prices. A manual Update Prices run now also triggers the analysis. Update Prices moved from 06:00 to 05:37 UTC, off the top of the hour, where GitHub's delays are worst. Page and doc text that promised "06:00/06:10 UTC" now says "each weekday morning, after the price update". Tested: both workflow files parse and read as intended. Not tested: `workflow_run` only fires from the copy on main, so the chain can only be seen working after this reaches main; GitHub can still start the 05:37 run late *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `.github/workflows/update-prices.yml`, `.github/workflows/generate-analysis.yml`, `index.html`, `README.md`, `Trading/AGENTS.md`, `CLAUDE.md`
- **Calendar times were New York time labelled UTC (#28)** — `update_calendar.py` kept Forex Factory's local New York clock time, so Non-Farm Payrolls showed as 08:30 "UTC" on the today banner and in the copy-prompt (really 13:30 UTC), and evening New York events sat on the wrong day. Times are now converted to UTC before saving, so dates and the "today" flag are UTC too. The gold "What moves" note said NFP is at 08:30 UTC; now 13:30 UTC (12:30 in US summer time). Tested with the feed mocked: winter NFP 08:30 New York → 13:30, summer NFP → 12:30, a 19:50 New York Tankan → 00:50 the next day (and flagged "today" on that day), UK GDP 02:00 New York → 07:00. The saved `calendar-data.js` still has the old New York times until the next live price run *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_calendar.py`, `index.html`, `Trading/AGENTS.md`
- **Calendar messages were out of date (#21)** — the price job's log said "USD/GBP/EUR events" though JPY is kept too (now lists the currencies it actually keeps), and "events in next 7 days" though the window is this week and next; the next-week 404 now logs as "next-week file not published, calendar shows this week only" instead of a raw error. On the dashboard, the calendar card title no longer says "Next 7 Days" and the copy-prompt heading says "this week" instead of "upcoming … next 7 days" (it lists this week's past events too). Tested with the feed mocked (404 on next week). Checking the saved run logs for "watch for next week's file" found it has been a 404 on every run sampled since at least 22 Sep, every weekday, so the calendar never shows next week (logged as #26). Also found and logged, not fixed: the scheduled jobs start 7–11 hours late (#27), and calendar times are New York time but labelled UTC (#28) *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_calendar.py`, `index.html`
- **Gold news card was always empty (#19)** — `update_news.py` asked Yahoo for `XAUUSD=X`, which returned 0 headlines on every run since the switch to Yahoo RSS (checked in the saved `news-data.js` history, 10 Nov to 30 Nov). It now asks for `GC=F` (gold futures), and if that is empty too, `GLD` (the gold ETF, the same kind of ticker that works for silver, SPX and oil). The docs already said `GC=F`; the code never did. Tested with the Yahoo fetch mocked: `GC=F` used when it has headlines, `GLD` tried when it has none, an empty card if both are empty. Not tested against Yahoo itself: the cloud sandbox can't reach it, so the first live run is the real test *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `update_news.py`, `Trading/AGENTS.md`
- **Twelve Data per-minute limit had no headroom (#20)** — the price workflow made 7 price calls and 1 calendar call inside about a minute, against the free plan's 8 a minute (my reading, not checked against Twelve Data's current terms). It now pauses 65 seconds after the fourth price fetch, so the calls go 4 then 3, and the calendar no longer calls Twelve Data at all: its `/economic_calendar` source returned 404 on every run and never added an event, so `update_calendar.py` is now Forex Factory only (the duplicate check is kept). Tested: the workflow file parses with the pause in place and no API key on the calendar step; `update_calendar.py` run with the Forex Factory feed mocked made only the two Forex Factory requests, dropped a duplicate and a non-relevant currency, and wrote a valid `calendar-data.js`. Not tested: a live workflow run. This also covers the dead-source half of #21; its stale "USD/GBP/EUR" log line is unchanged *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `.github/workflows/update-prices.yml`, `update_calendar.py`, `Trading/AGENTS.md`, `README.md`
- **Economic calendar stretched the page sideways on phones (#24)** — live on main whenever the calendar had events: at 375–414px the 383px table forced the page to 425px wide. Every card in the page column may now shrink to the screen and the calendar table scrolls inside its box. Missed in the #6 audits because the chart library was blocked in the test browser, so the page never drew the calendar; the audit now stubs the chart library. Also restored the #24 and #25 entries in `docs/ISSUES.md`, which the #23 docs commit had deleted by mistake *(cloud session, Claude Opus 5.5, 2026-11-30)*
  `index.html`, `docs/ISSUES.md`
- **Position calculator "£ account" used the wrong exchange rate** — it converted pounds to dollars with the current asset's price, so the risk was wrong for EUR/USD, gold, silver, SPX and oil, and would have been about 155x too high for USD/JPY. It now uses the GBP/USD price *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `index.html`

### Documentation
- **News back-test docs say Guardian only (#31)** — the script header, its missing-key message and the #18 phase 2 entry above no longer say an NY Times key is required or link the closed NYT sign-up page; NYT stays optional in the code *(cloud session, Claude Opus 5.5, 2026-12-01)*
  `Trading/backtest_news.py`, `Trading/CHANGELOG.md`
- **Released to main 2026-12-01 and checked on the first live run** — everything under [Unreleased] above reached main as `d71d8ae` after Kobi tested it ("all fine, OK for main" + "push"). Update Prices was run by hand and Generate AI Analysis started by itself. Live results: weekend candles dropped (106 per forex pair, 14 for gold), ATR GBP/USD 73 pips / EUR/USD 64 / USD/JPY 79 / gold $101 as predicted, 262 days of heatmap history, calendar in UTC (NFP 13:30), 17 gold headlines via `GC=F`, 2 Trump headlines, forecasts recorded and scored. Failed: CBOE refused the options download (403) for all three tickers; logged as #29. Also restored the "## Done" heading and #25 entry in `docs/ISSUES.md`, deleted by the #25 docs edit; #17 moved to Done in `docs/DECISIONS.md` *(cloud session, Claude Opus 5.5, 2026-12-01)*
  `docs/ISSUES.md`, `docs/DECISIONS.md`, `HANDOFF.md`, `desk/swingtrading-decision-desk.html`
- **Old GitHub issues #2–#6 closed (#23)** — each got a pointer comment to its number in `docs/ISSUES.md` (#11–#15) and was closed (#5 as completed, the rest as "not planned" with a "moved, not abandoned" comment); repository now has 0 open GitHub issues *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `docs/ISSUES.md`, `desk/swingtrading-decision-desk.html`
- **Issues #24 and #25 logged** — the economic calendar widens the page on phones (live on main) and forex/gold data includes weekend candles; both found while testing #12, each with a Desk card, neither fixed *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `docs/ISSUES.md`, `desk/swingtrading-decision-desk.html`
- **yfinance fallback retired (#10)** — closed out in `docs/DECISIONS.md`, the handoff and the Decision Desk; it was only a backlog idea from the Alpha Vantage days, so no code changed *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `docs/DECISIONS.md`, `HANDOFF.md`, `desk/swingtrading-decision-desk.html`
- **Standing rule "always log issues" and issues #19–#23** — `CLAUDE.md` gains the rule; logged from the USD/JPY run: gold news empty (#19), Twelve Data per-minute limit without headroom (#20), dead Twelve Data calendar source and stale log text (#21), no section menu on phones for Traders and Encyclopedia (#22), old GitHub issues #2–#6 still open (#23); each has a Desk card, none built *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `CLAUDE.md`, `docs/ISSUES.md`, `desk/swingtrading-decision-desk.html`
- **Doc fixes, handoff, claimed-threads rule, issue #18** — `HANDOFF.md` branch and status lines corrected (it still said #8 and `LICENSE` were on dev); `Trading/AGENTS.md` Encyclopedia section count 11 → 15; `CLAUDE.md` Decision Desk section gains the "one session per answer" rule after both sessions built the #7 trade log page; back-test-last-year idea logged as #18 in `docs/ISSUES.md` with a Desk card (not built) *(cloud session, Claude Sonnet 5.5, 2026-11-30)*
  `HANDOFF.md`, `Trading/AGENTS.md`, `CLAUDE.md`, `docs/ISSUES.md`, `desk/swingtrading-decision-desk.html`
- **#17B — Baseline and doc fixes** — `VERSION` file added (`0.8.0`); `Trading/CHANGELOG.md` converted from table format to Keep a Changelog headings; `README.md` gains a Troubleshooting section; `Trading/AGENTS.md` updated from 3-asset/GBP-only/Twelve-Data-calendar to 6-asset/multi-currency/Forex-Factory-primary scope. *(Local, Claude Sonnet 4.6)*
  `VERSION`, `Trading/CHANGELOG.md`, `README.md`, `Trading/AGENTS.md`
- **#8 — Encyclopedia sections 12–15 reviewed** — Sections 12 (Loss Recovery Protocol), 13 (Position Sizing Methods), 14 (Trading Efficiency), 15 (Trader Quotes & Principles) confirmed present in `Trading/encyclopedia.html` with sidebar nav links and scroll-spy IDs. Already live. `docs/DECISIONS.md` updated. *(Local, Claude Sonnet 4.6)*
  `Trading/encyclopedia.html` (no change — confirmed complete), `docs/DECISIONS.md`

---

## [0.8.0] - 2026-11-29

### Added
- **Trade log page (#7)** — new `Trading/trade-log.html` reads `Trading/trade_log.md` in the browser so the markdown stays the single source of truth. At-a-glance tiles (active count, closed count, win rate TP vs SL, total pips, wins/losses/flat), active and closed trade tables (BUY green, SELL red, outcome pills, +/- pips coloured), monthly summary, setup and outcome keys, logging rules, empty state while nothing is logged, readable fallback if the file cannot load. "Trade Log" link added to the header on all four pages ("Log" below 520px). Header spacing tightened at ≤440px and the brand word hidden at ≤360px because the fourth link made the brand overlap the nav at 375px (measured: -10px; now +11px at 375px, +7px at 320px). Tested at 320–1280px in light and dark. Cloud session's implementation kept after both sessions built it independently. *(Cloud, Claude Sonnet 5.5)*
  `Trading/trade-log.html`, `index.html`, `Trading/encyclopedia.html`, `Trading/traders.html`, `styles/site.css`
- **Trader profiles — Peterffy, Yass, Griffin** — three new cards in `Trading/traders.html` Quant section. Thomas Peterffy ($109B, automation pioneer, founder of Interactive Brokers), Jeff Yass (SIG co-founder, $77.8B, options market-maker, poker EV methodology), Ken Griffin (Citadel LLC, $67B AUM, $90.4B net gains since 1990, 2022 record 38.1%). Closes `docs/ISSUES.md` #11. *(Local, Claude Sonnet 4.6)*
  `Trading/traders.html`
- **Decision Desk** — `desk/swingtrading-decision-desk.html` created from template and published as a private Claude artifact with `comments` capability so "Send to Claude" works for async approvals between sessions. `docs/DECISIONS.md` created with open decisions #6–10 and done history #1–5. `docs/ISSUES.md` created. `CLAUDE.md` updated with Decision Desk block. *(Local, Claude Sonnet 4.6)*
  `desk/swingtrading-decision-desk.html`, `docs/DECISIONS.md`, `docs/ISSUES.md`, `CLAUDE.md`
- **CLAUDE.md** — added at repo root (auto-loaded by Claude Code at every session start); contains strict push rules (dev branch first, never push main without asking Kobi), news feed rule (Yahoo Finance RSS, never revert to Alpha Vantage), API secrets note, run commands, pointer to `Trading/AGENTS.md`. Fixes critical baseline gap: without it new sessions had no auto-loaded rules and could miss branch/news rules. *(Local, Claude Sonnet 4.6)*
  `CLAUDE.md`, `Trading/baseline-check.md`

### Changed
- **Mobile responsive pass (#6)** — `styles/site.css` compact header at ≤640px, light "Trading" word dropped at ≤440px; `index.html` asset sidebar becomes a sticky, horizontally scrollable pill strip under the header at ≤768px and `overview-grid` stacks to one column at mobile widths; `Trading/encyclopedia.html` tables scroll sideways inside their card at ≤640px. Tested: no sideways page scroll at 375px or 768px. *(Cloud, Claude Sonnet 5.5)*
  `styles/site.css`, `index.html`, `Trading/encyclopedia.html`

### Fixed
- **Traders hero count** — corrected from 13 to 14 (Simons, Wenfeng, Peterffy, Yass, Griffin, Soros, Tudor, Druckenmiller, Livermore, Darvas, Minervini, O'Neil, Buffett, Seykota). Decision Desk badge numbering changed from list position to project numbers (#n). *(Cloud, Claude Sonnet 5.5)*
  `Trading/traders.html`, `desk/swingtrading-decision-desk.html`

### Documentation
- Docs refresh and issue migration — `CLAUDE.md`: removed stale KANBAN rule, added DECISIONS/ISSUES/Desk rule; `Trading/FEATURES.md`: Alpha Vantage entry marked SUPERSEDED; backfilled OpenRouter reasoning fixes missing from CHANGELOG; GitHub Issues #2–#6 migrated into `docs/ISSUES.md` as #11–#15, new #16 (unusual options tracker) logged, `docs/DECISIONS.md` #17 added for baseline gaps. *(Cloud, Claude Sonnet 5.5)*
- Handoff rule added to `CLAUDE.md` — cloud and local sessions stay on the same page via `HANDOFF.md`: pull `main` and read it at session start; update and commit it on dev at session end; merge (never overwrite) if both sessions edited it; note the writing session in "Last active". *(Cloud, Claude Sonnet 5.5)*

---

## [0.7.0] - 2026-10-30

### Fixed
- **OpenRouter reasoning switched off, retry on empty content** — a scheduled run was served by GMICloud, which ignored `reasoning.max_tokens` and spent all 6000 tokens thinking (`content: null`, `finish_reason: length`). `generate_analysis.py` now sends `reasoning: {enabled: false}` (forced off as a stable output baseline), `max_tokens: 2500`, retries once on empty content, and logs `finish_reason` and provider. *(Cloud, Claude Sonnet 5.5, 2026-10-30)*
  `generate_analysis.py`
- **Reasoning token cap** — the 2026-08-05 bump was not enough; 4000 tokens all spent reasoning. Set `max_tokens: 6000` and `reasoning: {max_tokens: 2000}`. *(Cloud, Claude Sonnet 4.6, 2026-08-18 — pushed straight to main, dev-first rule breached)*
  `generate_analysis.py`
- **`max_tokens` 1500 → 4000** — run showed `reasoning_tokens: 1500` and `content: null`: the reasoning model used the entire token budget thinking with nothing left for the analysis output. *(Cloud, Claude Sonnet 4.6, 2026-08-05 — pushed straight to main, dev-first rule breached)*
  `generate_analysis.py`

---

## [0.6.0] - 2026-07-20

### Added
- **Liang Wenfeng trader profile** — full card in `Trading/traders.html` Quant Pioneer section. Stats: 57%+ peak annual gain, $14B AUM, DeepSeek V3 trained for $6M. Covers High-Flyer Capital Management (2016, AI-driven quant hedge fund) and DeepSeek (2023 spin-out, R1 release sent Nvidia down 17%); philosophy: consensus mispricing arbitrage, Moore's Law for alpha, open-source as culture. Wikipedia link. Sidebar nav + scroll-spy updated. *(Local, Claude Sonnet 4.6)*
  `Trading/traders.html`

### Changed
- **Header brand left-aligned** — removed `margin: 0 auto` from `.header-inner` in `styles/site.css` so the brand and nav links sit at the left edge of the content area, consistent with the left-sidebar dashboard layout. *(Local, Claude Sonnet 4.6)*
  `styles/site.css`

### Fixed
- **News feed — Alpha Vantage → Yahoo Finance RSS** — Alpha Vantage returning 403 (free-tier API key revoked or rate-limited). `update_news.py` rewritten to pull Yahoo Finance RSS feeds for each asset ticker; no API key required, always populated. Asset-ticker map: GBP/USD→`GBPUSD=X`, EUR/USD→`EURUSD=X`, XAU/USD→`GC=F`, Silver→`SLV`, SPX→`SPY`, WTI→`USO`. News card footer updated to "Powered by Yahoo Finance RSS". Calendar window also widened: was Monday-gated (empty Thu–Sun); now always fetches current week Mon–Sun plus next week. *(Local, Claude Sonnet 4.6)*
  `update_news.py`, `update_calendar.py`, `index.html`
- **Trend label uses price position vs EMAs** — `update_prices.py` trend classifier previously only compared EMA50 vs EMA200, so `e50 > e200` always showed `BULLISH BIAS` even when price was 15% below both EMAs. Expanded to 9 cases: `STRONG UPTREND` (price > e50 > e200), `STRONG DOWNTREND` (price < e50 < e200), `BULLISH BIAS`, `BEARISH BIAS`, `NEUTRAL`. *(Local, Claude Sonnet 4.6)*
  `update_prices.py`
- **Analysis workflow — null-content guard + model check** — `generate_analysis.py` crashed with `TypeError: expected string or bytes-like object, got 'NoneType'` when OpenRouter returned an empty response body (transient glitch). Added guard that raises a descriptive `ValueError` instead of letting `None` propagate into `parse_response`; confirmed `deepseek/deepseek-v4-flash` is live on OpenRouter. *(Local, Claude Sonnet 4.6)*
  `generate_analysis.py`

---

## [0.5.0] - 2026-07-03

### Added
- **EUR/USD and Silver as 5th and 6th assets** — `update_prices.py` + `generate_analysis.py` configs, both workflows gain fetch and analyse steps, `update_news.py` fetches EUR and Silver. `index.html`: sidebar pills ordered forex → metals → index → energy, asset context cards (EUR/USD "Fiber" with ECB/Fed drivers; Silver with industrial demand + gold/silver ratio), calendar explainers per asset, placeholder JS files. *(Cloud, Claude Fable 5)*
  `update_prices.py`, `generate_analysis.py`, `update_news.py`, both workflows, `index.html`
- **WTI Oil added** — `USOIL` and `WTI/USD` both 404 on Twelve Data free tier; switched to `USO` (United States Oil Fund ETF proxy). *(Cloud, Claude Fable 5)*
  `update_prices.py`, `generate_analysis.py`, both workflows, `index.html`

### Fixed
- **Silver proxy — XAG/USD → SLV** — `XAG/USD` also 404s on Twelve Data free tier (same issue as WTI); switched to `SLV` (iShares Silver Trust ETF) across `update_prices.py`, `generate_analysis.py`, both workflows, and `index.html` asset context card ("Silver (via SLV)"). *(Cloud, Claude Sonnet 5)*
  `update_prices.py`, `generate_analysis.py`, `index.html`, both workflows

### Changed
- **Strict branch rules added** — `Trading/BRANCHES.md` rewritten: all work goes to the dev branch first and gets checked on the Cloudflare dev preview before anything touches live; pushing `main` always requires asking Kobi first; bot-only exception for GitHub Actions daily data commits. Same rules added to top of `Trading/AGENTS.md`. *(Cloud, Claude Sonnet 5)*
  `Trading/BRANCHES.md`, `Trading/AGENTS.md`

---

## [0.4.0] - 2026-06-15

### Added
- **Dual-source economic calendar** — `update_calendar.py` rewritten to fetch from Forex Factory JSON (primary, no API key, always populated) and Twelve Data `/economic_calendar` (supplementary, adds events not in FF); dedup by normalised (date, currency, title prefix); `nextweek.json` 404 handled gracefully (FF publishes it near weekend). *(Local, Claude Sonnet 4.6)*
  `update_calendar.py`, `calendar-data.js`
- **Sims multi-agent integration** — `generate_analysis.py` gains `build_sims_topic()`: after each daily AI analysis, writes a one-paragraph debate prompt (`sims/topic-{slug}.txt`) containing full signal context (score, verdict, entry/stop/targets, R:R, price vs EMAs, ATR, RSI, MACD, patterns, invalidation) and a challenge question for multi-agent debate. *(Local, Claude Sonnet 4.6)*
  `generate_analysis.py`, `.github/workflows/generate-analysis.yml`
- **Branch infrastructure** — removed redundant `dev` branch; created `Trading/BRANCHES.md` (branch table, push sequence) and `Trading/KANBAN.md` (backlog table). *(Local, Claude Sonnet 4.6)*
  `Trading/BRANCHES.md`, `Trading/KANBAN.md`
- **Inline explainer panels + 1440px layout** — three full-width explainer cards on the dashboard: chart lines (EMA 50/200, Golden Cross, S/R), indicator guide (RSI, divergence, MACD, signal score /10), "What moves this asset" (switches content per asset: GBP/USD shows CPI/ECB/GDP; XAU shows real yields/FOMC/NFP/DXY/geopolitical; SPX shows FOMC/CPI/NFP/GDP/earnings). Site widened from 1200px to 1440px across all 3 pages. Copy AI Prompt expanded to 5 sections with calendar events, news sentiment, full AI verdict. *(Local, Claude Sonnet 4.6)*
  `index.html`, `Trading/encyclopedia.html`, `Trading/traders.html`
- **Price Overview 3-col layout** — "About This Asset" card (per-asset name, description, key drivers, session hours, pip value via `ASSET_CONTEXT` JS object) and "AI Quick Verdict" mini card (BUY/SELL/WAIT in colour, confidence, entry, stop, R:R). Candlestick Patterns list changed to flex-wrap. Full-width Pattern Guide card explains all 9 patterns. *(Local, Claude Sonnet 4.6)*
  `index.html`

### Changed
- **Shared CSS + comprehensive UI polish** — `styles/site.css` created as single source of truth for all header/nav CSS; all 3 pages link to it, eliminating copy-paste drift. Encyclopedia header bounce fixed. `Trading/traders.html`: sticky sidebar replaces jump-chip grid (10 traders grouped by archetype, scroll spy), Wikipedia link on every card, Back to top. Encyclopedia: full-width sticky search bar (`/` to focus, ESC to clear, amber highlight, match count), EMA 50/200 section expanded for beginners (formula, SMA vs EMA, weight cards, time-context, self-fulfilling prophecy explanation), collapsible sidebar sections. *(Local, Claude Sonnet 4.6)*
  `styles/site.css`, `index.html`, `Trading/encyclopedia.html`, `Trading/traders.html`

### Fixed
- **Traders sidebar scroll** — `scroll-margin-top: 74px` added to `.trader-card` so clicking a name in the sidebar scrolls to the card with header clearance. *(Local, Claude Sonnet 4.6)*
  `Trading/traders.html`

---

## [0.3.0] - 2026-06-06

### Added
- **Multi-asset pipeline** — `update_prices.py` rewritten with `ASSET` env var support; writes `prices-data-{slug}.js` + `window.PRICES_DATA_{SLUG}` per asset (GBP/USD, XAU/USD, SPX500USD); backward compat legacy files for GBP/USD. `generate_analysis.py` updated to read per-asset JSON. Both GitHub Actions workflows loop over all assets sequentially. `index.html` gains asset selector pills and `switchAsset()`. Placeholder JS files committed so the page doesn't 404 before first Action run. *(Local, Claude Sonnet 4.6)*
  `update_prices.py`, `generate_analysis.py`, both workflows, `index.html`
- **Economic calendar (Twelve Data)** — `update_calendar.py` fetches the next 7 days of high-impact USD/GBP/EUR events from Twelve Data `/economic_calendar`; writes `calendar-data.js`. Dashboard shows a warning banner for same-day events and a collapsible events table. *(Local, Claude Sonnet 4.6)* (Replaced by dual-source calendar in v0.4.0)
  `update_calendar.py`, `calendar-data.js`
- **Backtesting script** — `Trading/backtest.py` fetches 730 daily GBP/USD candles (≈2yr), runs all 9 pattern detectors across full history, measures outcomes at 5/10/20 candle horizons, classifies each signal by regime (Trending ↑/↓, Consolidating, Ranging); outputs `Trading/backtesting.md` with 6-section report (by pattern, by hold period, by regime, pattern×regime matrix, year-by-year, key findings). *(Local, Claude Sonnet 4.6)*
  `Trading/backtest.py`
- **Position size calculator** on the dashboard. *(Local, Claude Sonnet 4.6)*
  `index.html`

---

## [0.2.0] - 2026-06-05

### Added
- **Automated pipeline live** — `update_prices.py` fetches 200 daily OHLC candles from Twelve Data, calculates indicators (RSI, MACD, EMA, ATR), detects 9 candlestick patterns, writes `prices-data.js` + `prices.json`. `generate_analysis.py` calls OpenRouter (DeepSeek v4 Flash), parses structured response (DECISION / ENTRY / STOP_LOSS / TARGET_1 / TARGET_2 / RISK_REWARD / SCORE / ANALYSIS / INVALIDATION), writes `analysis-data.js` + `last_analysis.md`. GitHub Actions workflows run Mon–Fri at 06:00 and 06:10 UTC. `index.html` live dashboard on GitHub Pages. *(Local, Claude Sonnet 4.6)*
  `update_prices.py`, `generate_analysis.py`, `index.html`, both workflows, `README.md`
- **Candlestick chart + pattern checklist + in-browser OHLC calculator** — Lightweight Charts v4 chart with EMA 50/200 overlay and dashed AI S/R price lines; 9-pattern checklist with ✓/✗ replacing blank "none detected"; full JS port of `update_prices.py` indicator logic (EMA, RSI Wilder, MACD, ATR, all 9 pattern detectors, RSI divergence, 0–10 scoring) runs entirely in-browser on pasted OHLC JSON. `generate_analysis.py` updated to extract `SUPPORT_LEVELS` / `RESISTANCE_LEVELS` arrays. *(Local, Claude Sonnet 4.6)*
  `index.html`, `generate_analysis.py`
- **Alpha Vantage news sentiment feed** — `update_news.py` fetches 8 articles + per-ticker sentiment scores for GBP/USD, XAU/USD, SPX; news card renders below economic calendar; hidden when no data. *(Superseded by Yahoo Finance RSS in v0.6.0)* *(Local, Claude Sonnet 4.6)*
  `update_news.py`, `news-data.js`, `.github/workflows/generate-analysis.yml`, `index.html`
- **Encyclopedia sections 10–11** — Market Regime (uptrend/downtrend/consolidation table, regime filter rule, variable isolation guidance for backtesting) and Risk Management (1–2% rule, position size formula, worked GBP/USD example, risk rules table). *(Local, Claude Sonnet 4.6)*
  `Trading/encyclopedia.md`, `Trading/encyclopedia.html`
- **encyclopedia.html** — full styled HTML version of encyclopedia.md; fixed left sidebar nav (11 sections); IntersectionObserver scroll spy; dark/light theme; MACD 3-component explanation, EMA plain-English paragraph, ATR sub-section, weekend gap risk row in GBP/USD table, Section 9 recommended reading (12 traders table, Market Wizards series, trader archetypes). *(Local, Claude Sonnet 4.6)*
  `Trading/encyclopedia.html`

### Changed
- **Dashboard beginner-friendly pass** — collapsible "How to use" card (4-step guide: score thresholds, R/R meaning, encyclopedia + prompt workflow, trade logging); ATR label updated to "typical daily candle size · use for stop loss sizing"; trend badge shows EMA criteria below it; signal score card adds breakdown table (pattern/RSI/MACD histogram points); pattern checklist shows signal direction (e.g. "BULLISH REVERSAL"); R/R renamed "Risk / Reward" with "risk 1 to make X" sub-note; Confidence adds contextual sub-label. `macd_hist_improving` field added for score breakdown. *(Local, Claude Sonnet 4.6)*
  `index.html`, `update_prices.py`

### Documentation
- README adds browser calculator as primary no-setup option above Python CLI; encyclopedia Section 4 adds plain-English "what it is" explanations for RSI, MACD, EMA, ATR before existing threshold tables. *(Local, Claude Sonnet 4.6)*
- encyclopedia Section 9 — recommended reading: 12 traders/authors with books and credentials; Market Wizards series table; trader archetypes breakdown (macro swing, technical/mechanical, momentum/breakout, psychology, beginner foundation). *(Local, Claude Sonnet 4.6)*
- FEATURES.md + CHANGELOG.md synced to reflect all overnight work. *(Local, Claude Sonnet 4.6)*

---

## [0.1.0] - 2026-06-04

### Added
- **Python OHLC calculator** — `Trading/ohlc_calculator.py` calculates RSI(14) Wilder smoothing, MACD(12,26,9), EMA(50/200), ATR(14); detects 9 candlestick patterns on the last 5 candles; RSI divergence check over 20-candle lookback; 0–10 signal scoring per encyclopedia rules; outputs formatted analysis + pre-filled AI prompt to console and `Trading/analysis_output.txt`; supports Twelve Data + Alpha Vantage JSON. `Trading/run_calculator.bat` double-click runner. *(Local, Claude Sonnet 4.6)*
  `Trading/ohlc_calculator.py`, `Trading/ohlc_data.json`, `Trading/run_calculator.bat`, `Trading/requirements.txt`

### Documentation
- **Initial knowledge base** — `Trading/index.md` (OHLC data input template, AI analysis prompt, quick reference card, last analysis placeholder, resource links) + `Trading/encyclopedia.md` (full pattern recognition guide: 9 candlestick patterns, 13 chart patterns, S/R rules, RSI/MACD/EMA indicators, volume confirmation, GBP/USD characteristics, 0–10 scoring system with Python pseudocode). *(Local, Claude Sonnet 4.6)*
  `Trading/index.md`, `Trading/encyclopedia.md`
- **Prompt template + trade log** — `Trading/prompt_template.md` (3 prompt variants: quick scan, full deep analysis, entry/exit only, with tips table) + `Trading/trade_log.md` (active/closed trade tables, setup key, outcome key, monthly summary, logging rules). *(Local, Claude Sonnet 4.6)*
  `Trading/prompt_template.md`, `Trading/trade_log.md`
- **Project docs** — `Trading/AGENTS.md` (project purpose, file structure, workflow, scoring system, data sources, expansion guide), `Trading/CHANGELOG.md`, `Trading/FEATURES.md` (backlog with Python calculator, EUR/USD pair, HTML dashboard, Claude API automation). *(Local, Claude Sonnet 4.6)*
  `Trading/AGENTS.md`, `Trading/CHANGELOG.md`, `Trading/FEATURES.md`
