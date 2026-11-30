#!/usr/bin/env python3
"""
One-off: rebuild the forward-test history from git.

Every daily run committed analysis-data-{slug}.js, so each past AI call is still in the git history.
This script reads those calls back (the LAST version committed for each candle date wins), rebuilds the
daily candles from the price files that were committed alongside them, and scores everything with the
same rules as update_forecasts.py. These are real calls made at the time, not hindsight.

Needs the full history:  git fetch --unshallow   (if the clone is shallow)
Usage (from anywhere):   python Trading/backfill_forecasts.py
Writes forecast-data.js in the repo root; safe to re-run (already-scored records are kept).
"""

import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
os.chdir(ROOT)
sys.path.insert(0, ROOT)
import update_forecasts as uf  # noqa: E402

# GBP/USD used un-suffixed files before the multi-asset change
ANALYSIS_PATHS = {s: [f'analysis-data-{s}.js'] for s in uf.SLUGS}
ANALYSIS_PATHS['gbpusd'] = ['analysis-data.js', 'analysis-data-gbpusd.js']
PRICES_PATHS = {s: [f'prices-{s}.json'] for s in uf.SLUGS}
PRICES_PATHS['gbpusd'] = ['prices.json', 'prices-gbpusd.json']


def git(*args):
    r = subprocess.run(['git', *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def history(path):
    """[(commit, iso_time)] for a path, oldest first."""
    rows = [line.split(' ', 1) for line in git('log', '--format=%H %cI', '--', path).splitlines() if line.strip()]
    return list(reversed(rows))


def analysis_by_date(slug):
    """{candle_date: (commit_time, analysis dict)} keeping the latest-committed version of each date."""
    best = {}
    for path in ANALYSIS_PATHS[slug]:
        for commit, when in history(path):
            analysis = uf.parse_js_object(git('show', f'{commit}:{path}'))
            if not analysis or not analysis.get('date'):
                continue
            if analysis['date'] not in best or when >= best[analysis['date']][0]:
                best[analysis['date']] = (when, analysis)
    return best


def prices_history(slug):
    """([payloads oldest first as (iso_time, payload)], candles unioned with newer commits overriding older)."""
    versions, by_date = [], {}
    for path in PRICES_PATHS[slug]:
        for commit, when in history(path):
            try:
                data = json.loads(git('show', f'{commit}:{path}'))
            except json.JSONDecodeError:
                continue
            versions.append((when, data))
            for c in data.get('candles', []):
                by_date[c['date']] = c
    versions.sort(key=lambda v: v[0])
    payload, current = uf.load_prices(slug)
    for c in current:
        by_date[c['date']] = c
    return versions, [by_date[d] for d in sorted(by_date)]


def seen_at(versions, date, call_time):
    """Price/ATR shown to the AI: the latest prices file committed at or before the call that is for `date`."""
    for when, payload in reversed(versions):
        if when <= call_time:
            seen = uf.seen_from_payload(payload, date)
            if seen:
                return seen
    return None


def main():
    if git('rev-parse', '--is-shallow-repository').strip() == 'true':
        print('WARNING: shallow clone, so only recent history is visible. Run: git fetch --unshallow')
    assets = uf.load_store()
    print(f"{'asset':8} {'calls':>5} {'skipped':>9} {'scored 1d':>9} {'scored 5d':>9}  range")
    for slug in uf.SLUGS:
        calls = analysis_by_date(slug)
        versions, candles = prices_history(slug)
        made = skipped = 0
        for date in sorted(calls):
            call_time, analysis = calls[date]
            seen = seen_at(versions, date, call_time)
            rec = uf.make_record(analysis, candles, seen) if seen else None
            if rec is None:
                skipped += 1
                continue
            uf.upsert(assets[slug], rec)
            made += 1
        for rec in assets[slug]:
            uf.score_record(rec, candles)
        recs = assets[slug]
        h1 = sum(1 for r in recs if r.get('h1'))
        h5 = sum(1 for r in recs if r.get('h5'))
        span = f"{recs[0]['date']} -> {recs[-1]['date']}" if recs else '-'
        print(f'{slug:8} {len(recs):>5} {skipped:>9} {h1:>9} {h5:>9}  {span}')
    uf.save_store(assets)
    print(f'\nWritten: {uf.OUTPUT_JS}')


if __name__ == '__main__':
    main()
