# Baseline check — SwingTrading vs default-documentation

Checked: 2026-11-29. Baseline: `C:\ai\Programs\default-documentation`.

---

## Required files (template/)

| File | Status | Notes |
|---|---|---|
| `README.md` | ✅ Present | Good content; no troubleshooting table (baseline asks for one) |
| `CLAUDE.md` | ❌ **MISSING** | Most critical gap — auto-loaded by Claude Code; replaced by `AGENTS.md` which is NOT auto-loaded |
| `CHANGELOG.md` | ⚠️ Wrong format | Uses table rows, not `## Unreleased` / `## 0.1.0 (YYYY-MM-DD)` versioned format |
| `.gitignore` | ✅ Present | Covers .env, Python, OS, local settings |

---

## Optional files

| File | Status | Notes |
|---|---|---|
| `docs/DECISIONS.md` | ❌ Missing | No decision log; non-obvious choices (SPY proxy, FF calendar, Yahoo RSS) undocumented |
| `docs/ISSUES.md` | ❌ Missing | No issue tracker |
| `desk/decision-desk.html` | ❌ Missing | No Decision Desk |
| `LICENSE` | ❌ Missing | Public GitHub repo; no licence stated |

---

## Other gaps

| Item | Status | Notes |
|---|---|---|
| Version number | ❌ Missing | No MAJOR.MINOR.PATCH anywhere in code or docs |
| CLAUDE.md push rules | ❌ Missing | BRANCHES.md has the strict push rules but CLAUDE.md (auto-loaded) doesn't exist to enforce them in every session |
| AGENTS.md vs CLAUDE.md | ⚠️ Wrong tool | `Trading/AGENTS.md` is thorough but Claude Code doesn't auto-load it — rules get missed at session start |

---

## What's compliant

- `.gitignore` ✅ — covers secrets, Python, OS junk
- `README.md` ✅ — covers what/why/how, setup, secrets table, live URL
- `CHANGELOG.md` ✅ — present, newest-first, detailed; format differs from baseline but content is good
- `BRANCHES.md` ✅ — strict push rules clearly stated (cloud session wrote this)
- `AGENTS.md` ✅ — thorough project guide, file map, API keys, scoring, style rules

---

## Priority fixes (in order)

1. **Create `CLAUDE.md`** at repo root — short (~30 lines), auto-loaded. Minimum content:
   - Push rules (all work to `claude/friendly-dijkstra-lBUrd` first; never push main without asking Kobi)
   - News uses Yahoo Finance RSS — do NOT revert to Alpha Vantage
   - Run/check commands
   - Secrets: `.env` holds API keys, never commit
   - Point to `Trading/AGENTS.md` for full detail

2. **Add version number** — `version = "1.0.0"` in `update_prices.py` or a `VERSION` file; note in CHANGELOG

3. **Fix CHANGELOG format** — add `## Unreleased` section at top; existing table entries can stay

4. **Add `docs/DECISIONS.md`** — record key past decisions: SPY proxy, Yahoo RSS over Alpha Vantage, Cloudflare deploy, branch rules

---

## Branch rules (for cloud session's reference)

As rewritten by cloud session in `Trading/BRANCHES.md` and `Trading/AGENTS.md`:

- **`claude/friendly-dijkstra-lBUrd`** = dev branch. Push freely here. Preview: https://claude-friendly-dijkstra-lbu.swingtrading.pages.dev
- **`main`** = live. NEVER push without Kobi's explicit go-ahead. Live site: https://swingtrading.pages.dev
- Exception: GitHub Actions daily data commits go to main automatically — that is expected.
