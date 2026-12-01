#!/usr/bin/env python3
"""
backtest_news.py — Back-test phase 2 (#18).

For each turning point from phase 1 (backtest-turns.md), fetches up to 10
headlines from The Guardian in a window of 7 days before to 3 days after the
turn date, using asset-specific keywords.

Guardian only in practice (#31): NY Times closed new developer registrations
("no longer accepting new account registrations", seen 1 Dec 2026), so there is
no NYT key. The NYT code is kept and runs only if NYT_API_KEY is ever set.

Writes Trading/backtest-news.md.

Setup — add to .env (never commit):
  GUARDIAN_API_KEY=your_key    # free: open-platform.theguardian.com/access/
  NYT_API_KEY=your_key         # optional; NYT sign-ups closed as of 1 Dec 2026

Rate limits (free tier):
  Guardian: ~12 req/s, ~500/day
  NYT: 10 req/min, 4,000/day

Guardian only: 44 calls, well under a minute. With an NYT key it would be
~88 calls and ~5 minutes (NYT's 6 s delay).
"""

from __future__ import annotations
import datetime
import json
import os
import pathlib
import time
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
OUT = HERE / "backtest-news.md"

# -- load .env ---------------------------------------------------------------

_env_file = ROOT / ".env"
if _env_file.exists():
    for _line in _env_file.read_text(encoding="utf-8").splitlines():
        _line = _line.strip()
        if _line and not _line.startswith("#") and "=" in _line:
            _k, _, _v = _line.partition("=")
            os.environ.setdefault(_k.strip(), _v.strip())

GUARDIAN_KEY = os.environ.get("GUARDIAN_API_KEY", "")
NYT_KEY = os.environ.get("NYT_API_KEY", "")

# -- turning points from phase 1 ---------------------------------------------

TURNS: list[tuple[str, str, str, str]] = [
    # (asset, date, type, price)
    ("GBP/USD", "2026-05-01", "High (sell)", "1.36575"),
    ("GBP/USD", "2026-06-24", "Low (buy)",  "1.31416"),
    ("GBP/USD", "2026-07-15", "High (sell)", "1.35583"),
    ("GBP/USD", "2026-07-28", "Low (buy)",  "1.32733"),
    ("GBP/USD", "2026-08-21", "High (sell)", "1.36752"),
    ("GBP/USD", "2026-10-14", "Low (buy)",  "1.31382"),
    ("GBP/USD", "2026-11-04", "High (sell)", "1.35023"),
    ("EUR/USD", "2026-06-24", "Low (buy)",  "1.13239"),
    ("EUR/USD", "2026-08-20", "High (sell)", "1.17109"),
    ("USD/JPY", "2026-10-23", "Low (buy)",  "156.07"),
    ("Gold",    "2026-04-17", "High (sell)", "4887.93"),
    ("Gold",    "2026-06-11", "Low (buy)",  "4023.50"),
    ("Gold",    "2026-06-17", "High (sell)", "4383.62"),
    ("Gold",    "2026-06-30", "Low (buy)",  "3944.23"),
    ("Gold",    "2026-08-25", "High (sell)", "4697.66"),
    ("Gold",    "2026-11-02", "Low (buy)",  "3866.02"),
    ("Gold",    "2026-11-10", "High (sell)", "4149.01"),
    ("Silver",  "2026-04-17", "High (sell)", "75.16"),
    ("Silver",  "2026-04-29", "Low (buy)",  "64.13"),
    ("Silver",  "2026-05-13", "High (sell)", "80.86"),
    ("Silver",  "2026-07-17", "Low (buy)",  "49.61"),
    ("Silver",  "2026-08-28", "High (sell)", "64.31"),
    ("SPX",     "2026-03-30", "Low (buy)",  "629.28"),
    ("SPX",     "2026-06-02", "High (sell)", "760.40"),
    ("SPX",     "2026-06-09", "Low (buy)",  "722.59"),
    ("SPX",     "2026-06-15", "High (sell)", "756.68"),
    ("SPX",     "2026-06-26", "Low (buy)",  "716.58"),
    ("SPX",     "2026-07-15", "High (sell)", "755.58"),
    ("SPX",     "2026-07-29", "Low (buy)",  "729.10"),
    ("SPX",     "2026-08-13", "High (sell)", "779.37"),
    ("SPX",     "2026-09-16", "Low (buy)",  "749.60"),
    ("SPX",     "2026-10-06", "High (sell)", "781.62"),
    ("SPX",     "2026-11-20", "Low (buy)",  "686.75"),
    ("WTI",     "2026-04-07", "High (sell)", "143.98"),
    ("WTI",     "2026-04-17", "Low (buy)",  "110.35"),
    ("WTI",     "2026-04-29", "High (sell)", "151.63"),
    ("WTI",     "2026-05-07", "Low (buy)",  "127.38"),
    ("WTI",     "2026-05-18", "High (sell)", "154.08"),
    ("WTI",     "2026-07-02", "Low (buy)",  "102.42"),
    ("WTI",     "2026-07-23", "High (sell)", "142.33"),
    ("WTI",     "2026-08-05", "Low (buy)",  "113.86"),
    ("WTI",     "2026-09-15", "High (sell)", "163.35"),
    ("WTI",     "2026-10-06", "Low (buy)",  "141.76"),
    ("WTI",     "2026-10-30", "High (sell)", "171.82"),
]

# Asset keyword queries: broad enough to catch macro drivers for each market
GUARDIAN_QUERIES: dict[str, str] = {
    "GBP/USD": '"pound sterling" OR "Bank of England" OR sterling OR "UK economy"',
    "EUR/USD": "euro OR ECB OR \"European Central Bank\" OR eurozone",
    "USD/JPY": "yen OR \"Bank of Japan\" OR \"BoJ\" OR \"yen intervention\"",
    "Gold":    '"gold price" OR "precious metals" OR "gold rally"',
    "Silver":  '"silver price" OR "precious metals" OR "silver rally"',
    "SPX":     '"S&P 500" OR "stock market" OR "Federal Reserve" OR "Wall Street"',
    "WTI":     '"oil price" OR "crude oil" OR OPEC OR "oil supply"',
}

NYT_QUERIES: dict[str, str] = {
    "GBP/USD": "pound sterling Bank of England UK economy",
    "EUR/USD": "euro European Central Bank ECB eurozone",
    "USD/JPY": "yen Bank of Japan yen intervention",
    "Gold":    "gold price precious metals",
    "Silver":  "silver price precious metals",
    "SPX":     "S&P 500 stock market Federal Reserve",
    "WTI":     "oil price crude oil OPEC",
}


# -- helpers -----------------------------------------------------------------

def window(turn_date: str, before: int = 7, after: int = 3) -> tuple[str, str]:
    d = datetime.date.fromisoformat(turn_date)
    return (
        (d - datetime.timedelta(days=before)).isoformat(),
        (d + datetime.timedelta(days=after)).isoformat(),
    )


def fetch_guardian(asset: str, turn_date: str) -> list[dict]:
    from_date, to_date = window(turn_date)
    params = {
        "q":          GUARDIAN_QUERIES.get(asset, asset),
        "from-date":  from_date,
        "to-date":    to_date,
        "api-key":    GUARDIAN_KEY,
        "section":    "business",
        "order-by":   "relevance",
        "page-size":  "10",
    }
    url = "https://content.guardianapis.com/search?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        return [
            {
                "date":   a.get("webPublicationDate", "")[:10],
                "title":  a.get("webTitle", "").strip(),
                "source": "Guardian",
            }
            for a in data.get("response", {}).get("results", [])
            if a.get("webTitle")
        ]
    except Exception as exc:
        print(f"  Guardian error ({asset} {turn_date}): {exc}")
        return []


def fetch_nyt(asset: str, turn_date: str) -> list[dict]:
    from_date, to_date = window(turn_date)
    params = {
        "q":          NYT_QUERIES.get(asset, asset),
        "begin_date": from_date.replace("-", ""),
        "end_date":   to_date.replace("-", ""),
        "api-key":    NYT_KEY,
        "sort":       "relevance",
        "fl":         "headline,pub_date",
    }
    url = "https://api.nytimes.com/svc/search/v2/articlesearch.json?" + urllib.parse.urlencode(params)
    try:
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        docs = data.get("response", {}).get("docs", [])
        return [
            {
                "date":   d.get("pub_date", "")[:10],
                "title":  d.get("headline", {}).get("main", "").strip(),
                "source": "NYT",
            }
            for d in docs[:10]
            if d.get("headline", {}).get("main")
        ]
    except Exception as exc:
        print(f"  NYT error ({asset} {turn_date}): {exc}")
        return []


def dedup(headlines: list[dict]) -> list[dict]:
    seen: set[str] = set()
    out: list[dict] = []
    for h in sorted(headlines, key=lambda x: x["date"]):
        key = h["title"].lower()[:70]
        if key not in seen:
            seen.add(key)
            out.append(h)
    return out


# -- main --------------------------------------------------------------------

def main() -> None:
    if not GUARDIAN_KEY and not NYT_KEY:
        print(
            "No API keys found.\n"
            "Add to .env:\n"
            "  GUARDIAN_API_KEY=...   # free: open-platform.theguardian.com/access/\n"
            "  (NYT_API_KEY optional: NYT sign-ups closed as of 1 Dec 2026)\n"
            "Then re-run."
        )
        return

    sources_active = []
    if GUARDIAN_KEY:
        sources_active.append("Guardian")
    if NYT_KEY:
        sources_active.append("NYT")
    print(f"Sources: {', '.join(sources_active)}. {len(TURNS)} turning points.")
    if NYT_KEY:
        eta = len(TURNS) * 6.5
        print(f"ETA: ~{int(eta // 60)}m {int(eta % 60)}s (NYT rate limit).")
    print()

    results: dict[str, list[str]] = {}
    nyt_last_call = 0.0

    for i, (asset, turn_date, turn_type, price) in enumerate(TURNS, 1):
        from_d, to_d = window(turn_date)
        print(f"[{i:02d}/{len(TURNS)}] {asset:8s} {turn_date}  {turn_type}")

        headlines: list[dict] = []

        if GUARDIAN_KEY:
            g = fetch_guardian(asset, turn_date)
            headlines += g
            print(f"          Guardian: {len(g)} results")
            time.sleep(0.5)

        if NYT_KEY:
            # Respect 10 req/min — wait until 6.5 s since the last NYT call
            elapsed = time.monotonic() - nyt_last_call
            if elapsed < 6.5:
                time.sleep(6.5 - elapsed)
            n = fetch_nyt(asset, turn_date)
            nyt_last_call = time.monotonic()
            headlines += n
            print(f"          NYT:      {len(n)} results")

        unique = dedup(headlines)
        key = f"{asset}|{turn_date}"
        lines = [f"### {asset} · {turn_date} · {turn_type} @ {price}"]
        lines.append(f"_Window {from_d} → {to_d}_")
        lines.append("")
        if unique:
            for h in unique:
                lines.append(f"- **{h['date']}** [{h['source']}] {h['title']}")
        else:
            lines.append("_No headlines found in this window._")
        results[key] = lines
        print(f"          {len(unique)} unique headline(s)")

    # -- write report --------------------------------------------------------
    now = datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")
    src_note = " + ".join(sources_active)
    out_lines = [
        "# Back-test phase 2: news annotation (#18)",
        "",
        f"Generated {now} by `Trading/backtest_news.py`.",
        f"Sources: {src_note} (business/finance sections).",
        "Window: 7 calendar days before each turning point to 3 days after.",
        "Turning points are from `Trading/backtest-turns.md` (phase 1).",
        "",
        "---",
        "",
    ]

    current_asset = None
    for asset, turn_date, turn_type, price in TURNS:
        if asset != current_asset:
            current_asset = asset
            out_lines.append(f"## {asset}")
            out_lines.append("")
        key = f"{asset}|{turn_date}"
        out_lines.extend(results.get(key, [f"### {asset} · {turn_date}", "_Not fetched._"]))
        out_lines.append("")

    OUT.write_text("\n".join(out_lines), encoding="utf-8")
    print(f"\nWrote {OUT}")


if __name__ == "__main__":
    main()
