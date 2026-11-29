# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29 — #7 trade log tested and pushed to main
**Branches:** `origin/main` at `1272e68` (trade log on main); `origin/claude/friendly-dijkstra-lBUrd` at `1272e68` (same)

## Just done

- **#7 Trade log page** (both sessions, cloud version kept): `Trading/trade-log.html` reads `Trading/trade_log.md`; at-a-glance tiles, tables, keys. **Tested: "all fine" (2026-11-29). On main.**
- **#6 Mobile responsive pass** (cloud + local sessions): merged and on main (`6db552a`). **Kobi tested on phone: "all fine"** (2026-11-29)
- **Issue #11 — Trader profiles** (local session): Peterffy, Yass, Griffin on main
- **Docs refresh** — `CLAUDE.md`, `FEATURES.md`, `CHANGELOG.md` backfilled, issues migrated; `docs/DECISIONS.md` #17 added
- **Analysis workflow** — reasoning fix on main; analysis last succeeded 2026-11-24

## Waiting on Kobi

9 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Priority first:
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in daily run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now)
- **#17** Baseline gaps and out-of-date docs (B: all except LICENSE)

## Known issues / notes

- **Duplicate build on #7 (2026-11-29):** the cloud and local sessions both built the trade log page from the same Desk answer. The thread already showed a Claude "On it" reply when the cloud session started; the cloud session should have stopped and coordinated and did not. Resolution: merged on dev, keeping the cloud page (it reads `trade_log.md`; the local draft was static) and the header fix. **Next time: before building from a Desk answer, read the thread; if another session already replied "On it", leave it to them.**
- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC — Wikipedia research goes through local session
- Aug 5 and Aug 18 2026: cloud session pushed straight to main, breaching dev-first rule (logged in CHANGELOG)
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (`docs/ISSUES.md` #11)

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers
2. Refresh the Decision Desk and summarize
3. Build any cards Kobi has approved since
