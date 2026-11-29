# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** cloud session (Claude Sonnet 5.5), 2026-11-29, merging in the local session's notes from the same day
**Branches:** `main` and `claude/friendly-dijkstra-lBUrd` both at `b843b58` before this handoff commit ✓

## Just done

- **Issue #11 — Trader profiles** (local session): Peterffy, Yass and Griffin added to `Trading/traders.html` Quant section after Liang Wenfeng. Facts from Wikipedia. On main (`6b3646f`). **Kobi tested it: "all fine"** (Desk comment, 2026-11-29)
- **Hero count fixed** (cloud session): the Traders hero said "13 profiles" but there are 14 cards; now reads 14
- **Desk cleanup** (cloud session): tested card removed, #11 moved out of "In progress", badges show the real project number (#n), not list position
- **Docs refresh (on main)** — `CLAUDE.md` stale KANBAN rule replaced and Handoff rule added; `FEATURES.md` Alpha Vantage entry marked superseded; `CHANGELOG.md` backfilled with the OpenRouter reasoning fixes
- **GitHub issues migrated into `docs/ISSUES.md`** — GH #2→#11 through #16; `docs/DECISIONS.md` #17 added. GitHub Issues #2–#6 are still open on GitHub and can be closed
- **Analysis workflow** — reasoning fix (`ffefc2b`) is on main; analysis last succeeded 2026-11-24. If a run fails again, read the job log: it prints `finish_reason` and the provider

## Waiting on Kobi

10 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Recommended answer in brackets:
- **#6** Mobile responsive pass (A: go ahead next session)
- **#7** Trade log UI (A: dedicated page)
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in the daily news run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now; only covers SPY/USO/SLV)
- **#17** Baseline gaps and out-of-date docs (B: all except LICENSE; needs a licence choice)

Kobi's only Desk comment so far was the "all fine" on the trader profiles test.

## Known issues / notes

- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC, so anything needing the local `default-documentation` baseline goes through the local session
- The cloud session's default environment blocks `en.wikipedia.org` (proxy 403), so research that needs Wikipedia is best done by the local session. A personal cloud environment named `swingtrading` that allows it exists; a running session can't switch to it, so it only applies to a new session started on it
- Aug 5 and Aug 18 2026: the cloud session pushed `generate_analysis.py` fixes straight to main, breaching the dev-first rule (logged in CHANGELOG). Nothing else has gone to main without a yes
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (noted under #11 in `docs/ISSUES.md`)

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers sent while no chat was open
2. Refresh the Decision Desk and summarize
3. Build the approved cards (dev branch first — never push main without asking)
