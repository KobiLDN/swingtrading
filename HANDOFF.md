# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** cloud session (Claude Sonnet 5.5), 2026-11-29
**Branches:** `main` and `claude/friendly-dijkstra-lBUrd` both at `8fa58c7` before this handoff commit ✓

## Just done

- **Docs refresh (on main)** — `CLAUDE.md` stale KANBAN rule replaced; `FEATURES.md` Alpha Vantage news entry marked superseded; `CHANGELOG.md` backfilled with the OpenRouter reasoning fixes (Aug–Nov 2026) plus a new entry
- **GitHub issues migrated into `docs/ISSUES.md`** — GH #2→#11 (trader profiles), GH #3→#12 (forward-test predictions), GH #4→#13 (Trump posts), GH #5→#14 (done: empty AI responses), GH #6→#15 (green/red calendar heatmap), new #16 (unusual options activity tracker). GitHub Issues is no longer the tracker; the old issues are still open on GitHub and can be closed
- **`docs/DECISIONS.md` #17 added** — leftover baseline gaps plus out-of-date `Trading/AGENTS.md`
- **Decision Desk republished (version 2)** — 12 cards; comments feature carried over
- **Analysis workflow** — reasoning fix (`ffefc2b`) is on main; analysis last succeeded 2026-11-24. If a run fails again, read the job log: it now prints `finish_reason` and the provider

## Waiting on Kobi

12 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Recommended answer in brackets:
- **#6** Mobile responsive pass (A: go ahead next session)
- **#7** Trade log UI (A: dedicated page)
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#11** More trader profiles (A: Peterffy, Yass, Griffin first)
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
