# ISSUES.md

Issues for the SwingTrading project. Logged when you say "add issue".
Nothing is built until you OK it (on the Decision Desk or in chat: "go ahead", "fix it", "do it now").
Numbers are shared with `docs/DECISIONS.md` and never reused. "GH #n" is the old GitHub issue the item came from
(GitHub Issues is no longer the tracker; this file and the Desk are).

---

## Open

### #11 — Trader profiles from the Bloomberg Billionaires shortlist (GH #2)

Add profiles to `Trading/traders.html` (same card layout as Liang Wenfeng): Thomas Peterffy (Interactive Brokers), Jeff Yass (Susquehanna), Ken Griffin (Citadel), Changpeng Zhao (Binance), Masayoshi Son (SoftBank), Stephen Schwarzman (Blackstone).
Peterffy, Yass and Griffin are the strongest fit (quant/systematic). CZ adds a crypto angle; Son and Schwarzman are macro/conviction.
**Approved 2026-11-29: top three first** (Peterffy, Yass, Griffin). Status: **blocked on research access.** The cloud session cannot reach en.wikipedia.org (proxy 403; the Default environment allows no extra hosts). A `swingtrading` environment allowing it now exists, but a running session can't be moved onto it, so a new session started on that environment has to build this. No facts are written from memory.

### #12 — Forward-test predictions instead of backtests (GH #3)

Your words: make a prediction, then see tomorrow how close the AI was, based on current events impacting price.
Sketch: store each day's BUY/SELL/WAIT call with its levels, score it against the next day's candle, show a running hit-rate. The "current events" part would feed the news headlines into the prompt.
Waiting on: Desk card #12.

### #13 — Track Trump posts that move markets (GH #4)

Your questions: do we track it every hour, and is it on his social platform or in the media?
Facts: a GitHub Actions schedule can run hourly. His own posts are on Truth Social, which has no official public API; unofficial scrapers are fragile. Media coverage via RSS is the dependable route.
Waiting on: Desk card #13.

### #15 — Daily green/red calendar heatmap per asset (GH #6)

GitHub-contributions-style grid of up/down days per asset, shaded by move size in ATR units, with a stats strip (win rate, streaks, best/worst day). Needs `update_prices.py` `outputsize` 200 → 260 for a full year. Full spec is in GitHub issue #6.
Waiting on: Desk card #15.

### #16 — Unusual options activity tracker

From the Reddit thread about a claimed $3.4M NVDA call. Public data shows size, strike and premium but never the buyer, and the thread's own maths disputes the claim. Sketch: a daily `update_options.py` that scans option chains for SPY, USO and SLV and flags strikes where volume is more than 3x open interest with large premium. End-of-day only, and covers our assets, not NVDA.
Waiting on: Desk card #16.

---

## Done

### #14 — Analysis workflow crashed on empty OpenRouter response (GH #5)

**What happened:** `deepseek/deepseek-v4-flash` is a reasoning model and sometimes spent the whole token budget thinking, returning empty content. Fixed in stages: null-content guard (2026-07-20), larger `max_tokens` (2026-08-05), reasoning cap (2026-08-18, ignored by some providers), then reasoning switched off with one retry (2026-10-30; reached main 2026-11-29 as `ffefc2b`).
