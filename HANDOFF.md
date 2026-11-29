# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** cloud session (Claude Sonnet 5.5), 2026-11-29 — built #7 (trade log page) on dev after local pushed #6 to main
**Branches:** `main` has #6 (mobile pass); `claude/friendly-dijkstra-lBUrd` is one change ahead with the trade log page (#7), not on main yet

## Just done

- **#7 Trade log page BUILT on dev** (cloud session, after Kobi said A, dedicated page): `Trading/trade-log.html` reads `Trading/trade_log.md`; header link on all pages. Details in CHANGELOG. **Not on main; Kobi to try it first.** Test card on the Desk
- **Issue #11 — Trader profiles** (local session): Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section after Liang Wenfeng. Facts from Wikipedia. On main (`6b3646f`). **Kobi tested it: "all fine"** (Desk comment, 2026-11-29)
- **#6 Mobile responsive pass BUILT on dev** (cloud session, after Kobi said "start the mobile responsive pass"): header fixed on all pages, asset pill strip on mobile, overview grid stacks, Encyclopedia tables scroll. Details in CHANGELOG. **Not on main; Kobi to try it on a phone first** (dev preview). Chart not testable in the sandbox
- **Hero count fixed** (cloud session): the Traders hero said "13 profiles" but there are 14 cards; now reads 14
- **Desk cleanup** (cloud session): tested card removed, #11 moved out of "In progress", badges show the real project number (#n), not list position
- **Docs refresh (on main)** — `CLAUDE.md` stale KANBAN rule replaced and Handoff rule added; `FEATURES.md` Alpha Vantage entry marked superseded; `CHANGELOG.md` backfilled with the OpenRouter reasoning fixes
- **GitHub issues migrated into `docs/ISSUES.md`** — GH #2→#11 through #16; `docs/DECISIONS.md` #17 added. GitHub Issues #2–#6 are still open on GitHub and can be closed
- **Analysis workflow** — reasoning fix (`ffefc2b`) is on main; analysis last succeeded 2026-11-24. If a run fails again, read the job log: it prints `finish_reason` and the provider

## Waiting on Kobi

9 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Recommended answer in brackets:
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in the daily news run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now; only covers SPY/USO/SLV)
- **#17** Baseline gaps and out-of-date docs (B: all except LICENSE; needs a licence choice)

Kobi's Desk answers so far: "all fine" on the trader profiles test; #6 "start the mobile responsive pass" (built, awaiting his phone test — card on the Desk).

## Known issues / notes

- **Duplicate build on #7 (2026-11-29):** the cloud and local sessions both built the trade log page from the same Desk answer. The thread already showed a Claude "On it" reply when the cloud session started; the cloud session should have stopped and coordinated and did not. Resolution: merged on dev, keeping the cloud page (it reads `trade_log.md`; the local draft was static) and the header fix. **Next time: before building from a Desk answer, read the thread; if another session already replied "On it", leave it to them.**
- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC, so anything needing the local `default-documentation` baseline goes through the local session
- The cloud session's default environment blocks `en.wikipedia.org` (proxy 403), so research that needs Wikipedia is best done by the local session. A personal cloud environment named `swingtrading` that allows it exists; a running session can't switch to it, so it only applies to a new session started on it
- Aug 5 and Aug 18 2026: the cloud session pushed `generate_analysis.py` fixes straight to main, breaching the dev-first rule (logged in CHANGELOG). Nothing else has gone to main without a yes
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (noted under #11 in `docs/ISSUES.md`)

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers sent while no chat was open
2. Refresh the Decision Desk and summarize
3. **#7 trade log page:** see whether Kobi answered the "Try the latest build — trade log" card. If all fine, ask before merging dev to main. If problems, fix on dev. Note: `trade_log.md` is still an empty template, so the page shows its empty state until real trades are logged
4. Build any other cards Kobi has approved since
