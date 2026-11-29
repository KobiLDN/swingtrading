# HANDOFF.md

The last active session fills this in before ending. The next session reads it first.

---

**Last active:** local session (Claude Sonnet 4.6), 2026-11-29
**Branches:** `main` and `claude/friendly-dijkstra-lBUrd` both at `ffefc2b` ✓

## Just done

- **Decision Desk live** — `desk/swingtrading-decision-desk.html` published as private artifact with `comments` capability; link in `CLAUDE.md`
- **CLAUDE.md created** — auto-loads push rules + Yahoo RSS note at every session start (was the top baseline gap)
- **docs/DECISIONS.md + docs/ISSUES.md** — decision log and issue tracker created; open decisions #6–10
- **Trading/KANBAN.md removed** — replaced by the Decision Desk
- **OpenRouter reasoning fix cherry-picked** — `generate_analysis.py`: reasoning tokens disabled, retry on empty content (was on cloud branch only; now on main too)
- **Trading/baseline-check.md** — full baseline audit in the repo

## Waiting on Kobi

6 cards open on the Decision Desk (https://claude.ai/artifact/VC44R45YUAiMGVPckeyBXq):
- **#6** Mobile responsive pass — go ahead or not now?
- **#7** Trade log UI — dedicated page / dashboard card / skip?
- **#8** Encyclopedia sections 12–15 — ready to publish?
- **#9** USD/JPY as 7th asset — add it or not now?
- **#10** Retire yfinance fallback — yes or keep?
- **Test** Try CLAUDE.md auto-load + DD page

## Next session

1. Read `docs/DECISIONS.md`, `git log`, and the DD's comments for any answers sent while no chat was open
2. Refresh the Decision Desk and summarize
3. Build the approved cards (dev branch first — never push main without asking)
