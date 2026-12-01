# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-12-01 — #30 fixed (skip 7-day expiry); #18 script built and run (Guardian key added); Desk v24; nothing waiting on Kobi except push to main
**Branches:** `main` and `claude/friendly-dijkstra-lBUrd` are level at the release (plus bot data commits on main). Nothing waiting on dev.

## Just done

- **#29 options FIXED, live 1 Dec** (Kobi: "A", then "push"): CBOE accepts browser-style headers; SPY 82 flagged, USO 1, SLV 5. Logged #30 (same-day contracts dominate SPY list). The Desk/handoff follow-ups also reached main with this push (`0ba3639`)
- **RELEASED to main 2026-12-01** (`d71d8ae`): #12 forward test, #13 Trump headlines, #15 heatmap, #16 options, #19 gold news, #20 pause, #21/#26/#28 calendar, #22 Jump-to, #24 calendar width, #25 weekend candles, #27 job chaining, #18 phase 1 report. Ran Update Prices by hand; **Generate AI Analysis started by itself** (#27 works). Live checks: weekend candles dropped (106 per forex pair, 14 gold); ATR GBP/USD 73 pips (was 56), gold $101 (was $75); history 262 days; calendar times UTC (NFP 13:30); gold news 17 headlines via `GC=F`; Trump list 2; forecasts recorded and scored. **Failed: CBOE options 403 for SPY/USO/SLV → #29**
- **Fixed a docs slip:** the #25 commit had deleted the "## Done" heading and the #25 entry from `docs/ISSUES.md` (cut up to the next heading); restored. Lesson again: assert counts before and after any block cut
- **#18 back-test phase 1 BUILT on dev** (cloud session, Kobi: "A — prices-only first"): `Trading/backtest_turns.py` → `Trading/backtest-turns.md`. 80% of turns had a signal nearby vs ~69% by chance: no clear edge. Phase 2 (news) needs a year-back source, not researched; Desk card #18 asks whether the local session should research it
- **Merged latest `main` into dev and tried to push to main** after Kobi's Desk "all fine, OK for main": blocked by the safety check, which wants "push" typed in the chat. Dev is merge-clean with main; waiting for that word
- **#25 weekend candles dropped on dev** (cloud session, Kobi: "A — investigate, then drop"): confirmed (forex every weekend, gold some; quiet, market shut). `update_prices.py` drops Sat/Sun after the fetch. **First live run: forex/gold ATR up 15–35% (GBP/USD 56 → 72 pips), so stops, sizing and scores shift; expected**
- **#26 calendar labelled "this week only" on dev** (cloud session, Kobi: "A — accept"): card title/footer/empty message in `index.html`; next-week fetch kept in case it returns
- **#22 "Jump to" dropdown BUILT on dev** (cloud session, Kobi: "A"): `Trading/jump-to.js` (shared) builds a pinned dropdown from each page's side menu below 780px on Traders and Encyclopedia; styles in `styles/site.css`. All 29 sections tested at 375px
- **#16 Unusual options tracker BUILT on dev** (cloud session, Kobi: "A — small first version on SPY, USO, SLV"): `update_options.py` reads CBOE free delayed chains in the price job, flags volume > 3× OI with big premium; card on SPX/Oil/Silver; `Trading/test_options.py` 13 tests. **CBOE's JSON format is unverified** (cloud can't reach it; a GitHub-runner probe was refused by the safety check). Local session could check it: `python update_options.py` and look at `options-data.js`
- **#13 Trump headlines BUILT on dev** (cloud session, Kobi: "A — media headlines in the daily news run"): `update_news.py` scans all items of every feed plus `^GSPC`, `DX-Y.NYB`, `CL=F` for "Trump", keeps 14 days in `NEWS_DATA.trump`; card below News Sentiment. Mock-tested only (no Yahoo access from the cloud). Card is hidden until the first live news run fills it. On the Desk test card
- **#27 job timing changed on dev** (cloud session, Kobi: "A — chain + move off the hour"): Generate AI Analysis now triggers on Update Prices finishing (`workflow_run`, main only; skipped if prices failed); Update Prices cron 05:37 UTC. **After main: the next Update Prices run (scheduled or by hand) should start Generate AI Analysis by itself. Running Update Prices by hand is now enough; don't also dispatch the analysis or it runs twice**
- **#28 calendar times now UTC on dev** (cloud session, Kobi: "A — convert"): `update_calendar.py` converts Forex Factory's New York times to UTC before saving (NFP 13:30, not 08:30); gold note's NFP time fixed. Mock-tested; the saved `calendar-data.js` keeps New York times until the next live price run
- **#21 calendar messages fixed on dev** (cloud session, Kobi: "A — fix the messages and watch for next week's file"). Checking run logs found three new problems, logged with Desk cards, not fixed: **#26** Forex Factory's next-week file 404s on every run (since at least 22 Sep), **#27** scheduled jobs start 7–11 h late (13:00–18:00 UTC instead of 06:00), **#28** calendar times are New York time labelled UTC (NFP shows 08:30, really 13:30 UTC)
- **#19 gold news ticker changed on dev** (cloud session, Kobi: "A — try GC=F"): `update_news.py` uses `GC=F`, then `GLD` if empty (old `XAUUSD=X` gave 0 headlines every run since 10 Nov). Mock-tested only; the cloud sandbox can't reach Yahoo. **After it reaches main, check the gold news card has headlines**
- **#15 Up/down-day heatmap BUILT on dev** (cloud session, Kobi: "A — go ahead, build the heatmap"): card under News Sentiment in `index.html` (`renderHeatmap`); `update_prices.py` fetches 400 candles (was 200) and writes `history` = last 366 days of `[date, close, atr]`. Weekend candles are skipped (Monday vs Friday). Until a live price run, the card falls back to the 100 chart candles. **400 candles also changes EMA200 warm-up, so trend labels may shift a little on the first run.** On the shared Desk test card with the forward test
- **#20 Twelve Data headroom FIXED on dev** (cloud session, Kobi: "A — add a short pause and drop the dead calendar call"): `update-prices.yml` pauses 65 s after the fourth price fetch (calls go 4 then 3); `update_calendar.py` is Forex Factory only (the Twelve Data `/economic_calendar` call 404'd every run) and its step no longer gets the API key. Tested with the feed mocked; not seen live yet. This also did the dead-call half of **#21**; its stale log messages remain (Desk card updated)
- **#24 calendar overflow FIXED on dev** (cloud session, Kobi: "A — fix it"): CSS only in `index.html`; tested with the chart library stubbed (the reason it was missed). **It is a live bug, so it should reach main soon.** Dev also carries the untested forward test (#12), so if Kobi OKs #24 before #12, cherry-pick just the #24 commit onto main. (The #23 docs commit had deleted the #24/#25 entries from `docs/ISSUES.md`; restored)
- **#23 GitHub issues #2–#6 closed** (cloud session, Kobi: "A — close them with a pointer comment"): pointer comment on each, then closed; 0 open on GitHub. Not a file change beyond the docs
- **#12 Forward test BUILT on dev** (cloud session, Kobi: "A — go ahead"): `update_forecasts.py` + `forecast-data.js` + a "Forward test" card under the AI Analysis card + a new step in `generate-analysis.yml`; 577 real past calls backfilled from git history (`Trading/backfill_forecasts.py`; needs `git fetch --unshallow`); 17 scoring tests (`python -m unittest Trading/test_forecasts.py`). Early read: 57% right next day, 63% after 5 days across 164 BUY/SELL calls, WAIT on 71% of days (coin flip = 50%; windows overlap, assets correlate, model changed). **Not on main; Kobi to try it first.** After OK: merge, then run **Update Prices** once by hand, which now also starts **Generate AI Analysis** (#27), to confirm the new steps work live
- **Two findings logged, not fixed:** **#24 the economic calendar makes the page scroll sideways on phones, live on main now** (my #6 audits missed it because the chart library was blocked in my test browser; test with `LightweightCharts` stubbed) and **#25 forex/gold data includes weekend candles** (29 of 100 for FX, 14 for gold)
- **#10 yfinance fallback retired** (cloud session, Kobi: "A — retire"): docs-only; it was a backlog note, no code. Dev branch
- **Standing rule: "Always log issues"** (Kobi, 2026-11-30, now in `CLAUDE.md`): log any problem you notice in `docs/ISSUES.md` with a Desk card, even unasked, and fix only when told. Logged #19–#23 from the USD/JPY run (evidence in each entry). (#19 gold news: fixed on dev, see above.)
- **#9 USD/JPY is live** (cloud session, Kobi: "all fine, OK for main and run the workflows"): merged to main `2760051`; ran **Update Prices** then **Generate AI Analysis** by hand via `gh api` (the GitHub MCP tools are retired). Result: Twelve Data accepted `USD/JPY`, analysis BUY (medium), 8 Yahoo headlines via `JPY=X`. Still unverified: a JPY calendar event (none in the feed that week) and its badge colour. **Open finding, not fixed:** gold (`XAUUSD=X`) returned 0 Yahoo headlines, so its news card is empty — worth a look (try `GC=F`, which `AGENTS.md` lists)
- **Doc fixes + new issue** (cloud session, 2026-11-30, on dev): stale handoff lines corrected; `AGENTS.md` Encyclopedia section count 11 → 15; `CLAUDE.md` got the "claimed Desk threads" rule; back-test idea logged as **#18** with a Desk card (not built). Ask Kobi before main
- **#8 Encyclopedia sections 12–15 confirmed** (local session): Sections 12–15 were already committed to `Trading/encyclopedia.html` — Loss Recovery Protocol, Position Sizing Methods, Trading Efficiency, Trader Quotes & Principles. Sidebar nav links and scroll-spy IDs all present. `docs/DECISIONS.md` updated (#8 moved to Done). Decision Desk updated to v20 (count 7→6, #8 card removed, #8 added to Done table). CHANGELOG updated. **On main (`e46b06a`).**
- **#17B baseline fixes + LICENSE** (local session): `VERSION` (0.8.0), CHANGELOG to Keep a Changelog headings, README troubleshooting table, AGENTS.md 6-asset refresh, `LICENSE` (All Rights Reserved). **On main (`7b57979`) 2026-11-29.**
- **#7 Trade log page** (both sessions, cloud version kept): on main as `9d086c2`. Tested.
- **#6 Mobile responsive pass** (cloud + local sessions): on main. Tested on phone.
- **Issue #11 — Trader profiles**: Peterffy, Yass, Griffin on main.
- **Analysis workflow**: reasoning fix on main; last succeeded 2026-11-24.

## Waiting on Kobi

2 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Priority first:
- **#30 BUILT on dev:** `update_options.py` now skips contracts expiring within 7 days. 15/15 tests pass. Needs push to main + one live Update Prices run to verify.
- **#18 phase 2 BUILT and RUN:** `Trading/backtest_news.py` ran with Guardian key → `Trading/backtest-news.md` written. GBP/USD, EUR/USD, SPX, WTI have good coverage (10 headlines/turn). Gold, Silver, JPY are thin (Guardian business section coverage gap). NYT registrations closed — Guardian-only.
- **#30** same-day SPY options crowd the options list (A: skip contracts expiring within 7 days)

## Known issues / notes

- **#17 LICENSE**: done — "All Rights Reserved (KobiLDN)" added as `LICENSE`, on main.
- **Duplicate build on #7 (2026-11-29):** both sessions built the trade log from the same Desk answer. Lesson: before building from a Desk answer, read the thread; if another session already replied "On it", leave it to them.
- `Trading/AGENTS.md` was out of date (3 assets, Twelve Data calendar, GBP/USD-only scope) — fixed by #17B, on main (the Encyclopedia section count was corrected to 15 on 2026-11-30).
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC — Wikipedia research goes through local session.
- Aug 5 and Aug 18 2026: cloud session pushed straight to main, breaching dev-first rule (logged in CHANGELOG).
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (`docs/ISSUES.md` #11).

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers
2. Refresh the Decision Desk and summarize
3. If Kobi says OK for main: push dev to main (`git push origin claude/friendly-dijkstra-lBUrd:main`)
4. Build any other cards Kobi has approved since
