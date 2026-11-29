# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29 — merged cloud's mobile pass into local main; pushed merge to dev branch
**Branches:** `origin/main` at `3eccdd0`; `origin/claude/friendly-dijkstra-lBUrd` at `15f47a7` (mobile pass + merge); local main also at `15f47a7`

## Just done

- **Issue #11 — Trader profiles** (local session): Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section after Liang Wenfeng. Facts from Wikipedia. On main (`6b3646f`). **Kobi tested it: "all fine"** (Desk comment, 2026-11-29)
- **#6 Mobile responsive pass BUILT on dev** (cloud session, after Kobi said "start the mobile responsive pass"): header fixed on all pages, asset pill strip on mobile, overview grid stacks, Encyclopedia tables scroll. Details in CHANGELOG. **Not on main; Kobi to try it on a phone first** (dev preview). Chart not testable in the sandbox
- **Hero count fixed** (cloud session): the Traders hero said "13 profiles" but there are 14 cards; now reads 14
- **Desk cleanup** (cloud session): tested card removed, #11 moved out of "In progress", badges show the real project number (#n), not list position
- **Docs refresh (on main)** — `CLAUDE.md` stale KANBAN rule replaced and Handoff rule added; `FEATURES.md` Alpha Vantage entry marked superseded; `CHANGELOG.md` backfilled with the OpenRouter reasoning fixes
- **GitHub issues migrated into `docs/ISSUES.md`** — GH #2→#11 through #16; `docs/DECISIONS.md` #17 added. GitHub Issues #2–#6 are still open on GitHub and can be closed
- **Analysis workflow** — reasoning fix (`ffefc2b`) is on main; analysis last succeeded 2026-11-24. If a run fails again, read the job log: it prints `finish_reason` and the provider

## Waiting on Kobi

9 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Recommended answer in brackets:
- **#7** Trade log UI (A: dedicated page)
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

- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC, so anything needing the local `default-documentation` baseline goes through the local session
- The cloud session's default environment blocks `en.wikipedia.org` (proxy 403), so research that needs Wikipedia is best done by the local session. A personal cloud environment named `swingtrading` that allows it exists; a running session can't switch to it, so it only applies to a new session started on it
- Aug 5 and Aug 18 2026: the cloud session pushed `generate_analysis.py` fixes straight to main, breaching the dev-first rule (logged in CHANGELOG). Nothing else has gone to main without a yes
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (noted under #11 in `docs/ISSUES.md`)

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers sent while no chat was open
2. Refresh the Decision Desk and summarize
3. **#6 mobile pass:** see whether Kobi answered the "Try the latest build — mobile pass" card. If all fine, ask before merging dev to main. If problems, fix on dev
4. Build any other cards Kobi has approved since
