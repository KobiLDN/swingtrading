# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** cloud session (Claude Sonnet 5.5), 2026-11-30 — synced to main, fixed stale handoff lines, logged #18, added the "claimed threads" rule
**Branches:** `main` at `e46b06a`; `claude/friendly-dijkstra-lBUrd` is ahead by the docs commit that wrote this note

## Just done

- **Doc fixes + new issue** (cloud session, 2026-11-30, on dev): stale handoff lines corrected; `AGENTS.md` Encyclopedia section count 11 → 15; `CLAUDE.md` got the "claimed Desk threads" rule; back-test idea logged as **#18** with a Desk card (not built). Ask Kobi before main
- **#8 Encyclopedia sections 12–15 confirmed** (local session): Sections 12–15 were already committed to `Trading/encyclopedia.html` — Loss Recovery Protocol, Position Sizing Methods, Trading Efficiency, Trader Quotes & Principles. Sidebar nav links and scroll-spy IDs all present. `docs/DECISIONS.md` updated (#8 moved to Done). Decision Desk updated to v20 (count 7→6, #8 card removed, #8 added to Done table). CHANGELOG updated. **On main (`e46b06a`).**
- **#17B baseline fixes + LICENSE** (local session): `VERSION` (0.8.0), CHANGELOG to Keep a Changelog headings, README troubleshooting table, AGENTS.md 6-asset refresh, `LICENSE` (All Rights Reserved). **On main (`7b57979`) 2026-11-29.**
- **#7 Trade log page** (both sessions, cloud version kept): on main as `9d086c2`. Tested.
- **#6 Mobile responsive pass** (cloud + local sessions): on main. Tested on phone.
- **Issue #11 — Trader profiles**: Peterffy, Yass, Griffin on main.
- **Analysis workflow**: reasoning fix on main; last succeeded 2026-11-24.

## Waiting on Kobi

7 cards on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq). Priority first:
- **#9** USD/JPY as 7th asset (B: not now)
- **#10** Retire yfinance fallback (A: retire)
- **#12** Forward-test predictions (A: go ahead)
- **#13** Trump headlines (A: media headlines in daily run)
- **#15** Green/red calendar heatmap (A: go ahead)
- **#16** Unusual options tracker (B: not now)
- **#18** Back-test last year: best buy/sell points + what news caused them (A: prices-only phase first)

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
