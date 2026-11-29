# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29
**Branches:** `main` at `e7ff42e`; `claude/friendly-dijkstra-lBUrd` will be one commit ahead after this push ✓

## Just done

- **Issue #11 — Trader profiles** (local session, 2026-11-29): Thomas Peterffy, Jeff Yass, Ken Griffin added to `Trading/traders.html` Quant section after Liang Wenfeng. Facts from Wikipedia. Hero "10 profiles" → "13 profiles"; sidebar + scroll-spy updated. `docs/ISSUES.md` #11 moved to Done. CHANGELOG updated. Dev branch only — not yet on main.
- **Docs refresh (on main, cloud session)** — `CLAUDE.md` stale KANBAN rule replaced; `FEATURES.md` Alpha Vantage news entry marked superseded; `CHANGELOG.md` backfilled with the OpenRouter reasoning fixes (Aug–Nov 2026)
- **GitHub issues migrated into `docs/ISSUES.md`** — GH #2→#11 through #16; `docs/DECISIONS.md` #17 added; Decision Desk republished with 12 cards
- **Analysis workflow** — reasoning fix (`ffefc2b`) is on main; analysis last succeeded 2026-11-24. If a run fails again, read the job log: it now prints `finish_reason` and the provider

## Waiting on Kobi

12 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Recommended answer in brackets:
- **#6** Mobile responsive pass (A: go ahead next session)
- **#7** Trade log UI (A: dedicated page)
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#11** ~~More trader profiles~~ — DONE (Peterffy, Yass, Griffin added)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in the daily news run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now; only covers SPY/USO/SLV)
- **#17** Baseline gaps and out-of-date docs (B: all except LICENSE; needs a licence choice)
- **Test** Skim `docs/ISSUES.md`, check CLAUDE.md auto-load and the Desk page

No answers had arrived as Desk comments at last check.

## Known issues / notes

- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC, so anything needing the local `default-documentation` baseline goes through the local session
- Aug 5 and Aug 18 2026: the cloud session pushed `generate_analysis.py` fixes straight to main, breaching the dev-first rule (logged in CHANGELOG). Nothing else has gone to main without a yes

## Next session

1. Read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers sent while no chat was open
2. Refresh the Decision Desk and summarize
3. Build the approved cards (dev branch first — never push main without asking)
