# DECISIONS.md

Numbered decisions for the SwingTrading project. Numbers are never reused or renumbered.
Open decisions have options and a recommendation. Done decisions record the answer in your words.

---

## Open

### #7 — Trade log UI

**Question:** How to surface trade_log.md on the live site?
- Dedicated page at /Trading/trade-log.html keeps dashboard clean
- Collapsible card on dashboard keeps everything in one place
- Skip: stays as markdown only
- Recommended: **A — dedicated page**

Options: A: Dedicated page /Trading/trade-log.html · B: Collapsible card on dashboard · C: Skip

---

### #8 — Encyclopedia sections 12–15

**Question:** Sections 12–15 written locally — ready to review and publish to encyclopedia.html?
- Recommended: **A — go ahead**

Options: A: Review + publish · B: Not now

---

### #9 — USD/JPY expansion

**Question:** Add USD/JPY as a 7th asset?
- Twelve Data free tier supports it
- Safe-haven currency, BOJ intervention risk
- Recommended: **B — not now, 6 assets is enough**

Options: A: Add it · B: Not now

---

### #10 — Retire yfinance fallback from backlog

**Question:** Remove yfinance fallback from the backlog?
- Was planned as supplement to Alpha Vantage news
- Alpha Vantage is gone; Yahoo Finance RSS is now the primary (no API key needed)
- Recommended: **A — retire it**

Options: A: Retire — Yahoo RSS replaced it · B: Keep as potential fallback for Yahoo RSS gaps

---

### #17 — Remaining baseline and doc-drift fixes

**Question:** Which of the leftover baseline gaps do we fix, and when?
- Version number: none anywhere in code or docs (baseline wants MAJOR.MINOR.PATCH)
- CHANGELOG format: table rows today; baseline wants `## Unreleased` / `## 0.1.0 (YYYY-MM-DD)` headings
- `LICENSE`: missing on a public repo (needs you to pick a licence; MIT is the common default)
- README: no troubleshooting table
- `Trading/AGENTS.md` is out of date: still says 3 assets, Twelve Data calendar and GBP/USD-only scope (found in this review)
- Recommended: **B — version number, CHANGELOG format, README troubleshooting and the AGENTS.md refresh now; LICENSE once you choose a licence**

Options: A: Do all of it, LICENSE as MIT · B: Everything except LICENSE · C: Not now

---

## Done

### #6 — Mobile responsive pass

**Answer:** "A — go ahead with mobile pass next session" (Decision Desk, 2026-11-29)
**What happened:** Approved. Queued for the next working session. Not built yet. Plan: define breakpoints in `styles/site.css` (and `index.html` where needed), stack panels for 375px and 768px viewports, test on mobile. Dev branch first; ask Kobi before main.

---

### #5 — Dev-first branch workflow

**Answer:** "rewrite BRANCHES.md with strict rules" (cloud session, 2026-07-03)
**What happened:** BRANCHES.md rewritten with two strict rules: all work to `claude/friendly-dijkstra-lBUrd` first; never push main without asking Kobi. Same rules added to AGENTS.md. CLAUDE.md now auto-loads these at every session start.

---

### #4 — Yahoo Finance RSS for news

**Answer:** "don't revert to Alpha Vantage" (cloud session, 2026-07-20)
**What happened:** `update_news.py` rewritten to use Yahoo Finance RSS. No API key required. Asset ticker map: GBP/USD→GBPUSD=X, EUR/USD→EURUSD=X, XAU/USD→GC=F, Silver→SLV, SPX→SPY, WTI→USO. Alpha Vantage key was revoked/rate-limited.

---

### #3 — SLV as Silver proxy

**Answer:** "fix Silver" (cloud session, 2026-07-03)
**What happened:** Switched from XAG/USD (404 on Twelve Data free tier) to SLV (iShares Silver Trust ETF). Same pattern as USO and SPY proxies.

---

### #2 — USO as WTI proxy

**Answer:** "add Oil" (cloud session, 2026-07-02)
**What happened:** USOIL and WTI/USD both 404 on Twelve Data free tier. Switched to USO (United States Oil Fund ETF proxy).

---

### #1 — SPY as SPX proxy

**Answer:** "add SPX" (local session, 2026-06-06)
**What happened:** SPX500USD not on Twelve Data free tier. Switched to SPY (S&P 500 ETF). 99.9%+ correlation, free tier supported.
