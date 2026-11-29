# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29 — #17B baseline fixes on dev branch
**Branches:** `origin/main` at `9d086c2`; `origin/claude/friendly-dijkstra-lBUrd` at `a997b2e` (#17B docs commit)

## Just done

- **#17B baseline fixes** (local session): `VERSION` (0.8.0), CHANGELOG to Keep a Changelog headings, README troubleshooting table, AGENTS.md 6-asset refresh. On dev branch (`a997b2e`). **Waiting to push to main** — ask Kobi.
- **#7 Trade log page** (both sessions, cloud version kept): on main as `9d086c2`. Tested.
- **#6 Mobile responsive pass** (cloud + local sessions): on main. Tested on phone.
- **Issue #11 — Trader profiles**: Peterffy, Yass, Griffin on main.
- **Analysis workflow**: reasoning fix on main; last succeeded 2026-11-24.

## Waiting on Kobi

7 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Priority first:
- **#8** Encyclopedia sections 12–15 (A: review and publish)
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in daily run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now)
- **#17B on dev** — push to main? (ask Kobi; LICENSE still pending — Kobi to pick MIT / Apache / GPL)

## Known issues / notes

- **#17 LICENSE**: Kobi was asked to choose. Session explained MIT (recommended for a personal trading dashboard) vs Apache 2.0, GPL v3, AGPL v3. No licence chosen yet.
- **Duplicate build on #7 (2026-11-29):** both sessions built the trade log from the same Desk answer. Lesson: before building from a Desk answer, read the thread; if another session already replied "On it", leave it to them.
- `Trading/AGENTS.md` was out of date (3 assets, Twelve Data calendar, GBP/USD-only scope) — fixed by #17B on dev branch.
- The cloud session cannot read `C:\` or `G:\` on Kobi's PC — Wikipedia research goes through local session.
- Aug 5 and Aug 18 2026: cloud session pushed straight to main, breaching dev-first rule (logged in CHANGELOG).
- CZ, Son and Schwarzman remain candidate trader profiles for a future pass (`docs/ISSUES.md` #11).

## Next session

1. Pull `main`, then read `docs/DECISIONS.md`, `docs/ISSUES.md`, `git log`, and the Desk's comments for any answers
2. Refresh the Decision Desk and summarize
3. If Kobi says OK for main: push dev to main (`git push origin claude/friendly-dijkstra-lBUrd:main`)
4. Build any other cards Kobi has approved since
