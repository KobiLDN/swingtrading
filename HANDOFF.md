# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29 — built trade log page (#7), pushed to dev branch
**Branches:** `origin/main` at `6db552a` (mobile pass merged); `origin/claude/friendly-dijkstra-lBUrd` at `0e8c88b` (trade log page); local main also at `0e8c88b`

## Just done

- **#7 Trade log page** (local session): `Trading/trade-log.html` built — Active Trades, Closed Trades, Monthly Summary, Setup Key (16 setups), Outcome Key, Notes rules. Nav link added to all four pages. On dev branch (`0e8c88b`). **Awaiting Kobi's review on dev before main** — "Try the latest build" card on the Desk
- **#6 Mobile responsive pass** (cloud + local sessions): merged and pushed to main (`6db552a`). Header, asset pill strip, overview grid, Encyclopedia tables. **Kobi tested on phone: "all fine"** (2026-11-29)
- **Issue #11 — Trader profiles** (local session): Peterffy, Yass, Griffin on main
- **Docs refresh** — `CLAUDE.md`, `FEATURES.md`, `CHANGELOG.md` backfilled, issues migrated
- **Analysis workflow** — reasoning fix on main; analysis last succeeded 2026-11-24

## Waiting on Kobi

9 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Priority first:
- **Try the latest build — trade log** (top card): test dev preview, say "all fine" to push to main
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in daily run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now)
- **#17** Baseline gaps and out-of-date docs (B: all except LICENSE)

## Known issues / notes

- `Trading/AGENTS.md` is out of date (3 assets, Twelve Data calendar, GBP/USD-only scope). Covered by #17; not fixed yet
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC — Wikipedia research goes through local session
- Aug 5 and Aug 18 2026: cloud session pushed straight to main, breaching dev-first rule (logged in CHANGELOG)
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (`docs/ISSUES.md` #11)

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers
2. Refresh the Decision Desk and summarize
3. **Trade log test card:** if Kobi said "all fine", ask before pushing `0e8c88b` to main
4. Build any other approved cards
