#!/usr/bin/env python3
"""
Forward test: keep every daily AI call and score it against what the market did next.

Reads   analysis-data-{slug}.js   (today's call, written by generate_analysis.py)
        prices-{slug}.json        (daily candles, written by update_prices.py)
Writes  forecast-data.js          -> window.FORECAST_DATA = { generated, horizons, assets: { slug: [records] } }

One record per asset per candle date:
  { date, decision, confidence, score, model, price, atr, entry, stop, t1, t2,
    h1: {...} | null, h5: {...} | null }

Scoring rules (daily candles only, so they are deliberately simple and conservative):
  - Reference price is the price the AI was shown (the `price` in prices-{slug}.json at the time), not the
    candle's final close: forex and gold candles are still forming when the analysis runs. The AI's own
    "entry" is ignored.
  - Horizons: 1 and 5 daily candles after the call day. h1 is the close of the next candle, so for forex it
    includes the rest of the call day. Stop/target checks use only those later candles (the rest of the call day
    is not checked). A horizon is scored once that many later candles exist.
  - BUY/SELL "direction ok": the close at the horizon is above (BUY) / below (SELL) the reference price.
  - BUY/SELL "plan" outcome: scanning the later candles in order, did the stop or target 1 get touched first?
    If one candle touches both, it counts as the stop (we cannot know the order inside a day).
    Levels that don't make sense (e.g. BUY with a stop above the price) are not scored.
  - WAIT is not right or wrong. We record whether price still moved more than 1 ATR (a trade that was skipped).

Usage:
    python update_forecasts.py          # record today's calls, score anything now scoreable
"""

import json
import os
import re
import sys
from datetime import datetime, timezone

SLUGS      = ['gbpusd', 'eurusd', 'usdjpy', 'xauusd', 'xagusd', 'spx', 'oil']
HORIZONS   = (1, 5)
OUTPUT_JS  = 'forecast-data.js'
DECISIONS  = ('BUY', 'SELL', 'WAIT')


# ── Reading files ──────────────────────────────────────────────────────────────

def parse_js_object(text):
    """'window.X = {...};' -> dict (None if the file holds null or is unreadable)."""
    try:
        start, end = text.index('{'), text.rindex('}')
        return json.loads(text[start:end + 1])
    except (ValueError, json.JSONDecodeError):
        return None


def load_js(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as f:
        return parse_js_object(f.read())


def load_prices(slug):
    """(payload, candles) from prices-{slug}.json; (None, []) if missing."""
    path = f'prices-{slug}.json'
    if not os.path.exists(path):
        return None, []
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    return data, sorted(data.get('candles', []), key=lambda c: c['date'])


def load_candles(slug):
    return load_prices(slug)[1]


def seen_from_payload(payload, date):
    """The price/ATR the AI was shown, if this prices payload is for the call's candle date."""
    if payload and payload.get('date') == date and payload.get('price') is not None:
        return {'price': float(payload['price']), 'atr': float(payload['atr']) if payload.get('atr') else None}
    return None


def parse_num(value):
    """'1.3337', 1.3337, '1.3337 (limit)' -> float; 'N/A', None, '' -> None."""
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    m = re.search(r'-?\d+(?:\.\d+)?', str(value))
    return float(m.group()) if m else None


def parse_score(value):
    m = re.match(r'\s*(\d+)', str(value or ''))
    return int(m.group(1)) if m else None


# ── Maths ──────────────────────────────────────────────────────────────────────

def atr14(candles, idx):
    """Simple 14-candle average true range ending at candles[idx] (None if not enough history)."""
    if idx < 14:
        return None
    trs = []
    for k in range(idx - 13, idx + 1):
        c, prev_close = candles[k], candles[k - 1]['close']
        trs.append(max(c['high'] - c['low'], abs(c['high'] - prev_close), abs(c['low'] - prev_close)))
    return sum(trs) / 14


def clean_levels(decision, price, stop, t1, t2):
    """Return (stop, t1, t2) if they make sense for the direction, else (None, None, None)."""
    if decision not in ('BUY', 'SELL') or stop is None or t1 is None:
        return None, None, None
    if decision == 'BUY':
        if not (stop < price < t1):
            return None, None, None
        if t2 is not None and t2 <= t1:
            t2 = None
    else:
        if not (t1 < price < stop):
            return None, None, None
        if t2 is not None and t2 >= t1:
            t2 = None
    return stop, t1, t2


def score_horizon(rec, candles, idx, h):
    """Score one record over h later candles. None if those candles don't exist yet."""
    j = idx + h
    if j >= len(candles):
        return None

    price, atr, decision = rec['price'], rec.get('atr'), rec['decision']
    window = candles[idx + 1: j + 1]
    close_h = window[-1]['close']
    out = {'close': round(close_h, 6), 'move_pct': round((close_h / price - 1) * 100, 3)}

    if decision == 'WAIT':
        out['dir_ok'] = None
        out['big_move'] = (abs(close_h - price) > atr) if atr else None
        return out

    out['dir_ok'] = (close_h > price) if decision == 'BUY' else (close_h < price)
    stop, t1, t2 = rec.get('stop'), rec.get('t1'), rec.get('t2')
    if stop is None:
        out.update(stop=None, t1=None, t2=None, first=None, ambiguous=False)
        return out

    stop_hit = t1_hit = t2_hit = ambiguous = False
    first = None
    for c in window:
        if decision == 'BUY':
            s, a = c['low'] <= stop, c['high'] >= t1
            b = t2 is not None and c['high'] >= t2
        else:
            s, a = c['high'] >= stop, c['low'] <= t1
            b = t2 is not None and c['low'] <= t2
        if first is None:
            if s and a:
                first, ambiguous = 'stop', True
            elif s:
                first = 'stop'
            elif a:
                first = 't1'
        stop_hit, t1_hit, t2_hit = stop_hit or s, t1_hit or a, t2_hit or b
    out.update(stop=stop_hit, t1=t1_hit, t2=t2_hit, first=first, ambiguous=ambiguous)
    return out


# ── Records ────────────────────────────────────────────────────────────────────

def make_record(analysis, candles, seen=None):
    """Build an unscored record from an analysis file and the candles. None if it can't be used.
    `seen` = {'price', 'atr'} the AI was shown; without it we fall back to the candle's close and a computed ATR."""
    decision = str(analysis.get('decision', '')).strip().upper()
    date = analysis.get('date')
    if decision not in DECISIONS or not date:
        return None
    idx = next((i for i, c in enumerate(candles) if c['date'] == date), None)
    if idx is None:
        return None
    price = seen['price'] if seen else candles[idx]['close']
    stop, t1, t2 = clean_levels(decision, price,
                                parse_num(analysis.get('stop_loss')),
                                parse_num(analysis.get('target_1')),
                                parse_num(analysis.get('target_2')))
    atr = seen['atr'] if seen and seen.get('atr') else atr14(candles, idx)
    return {
        'date':       date,
        'decision':   decision,
        'confidence': str(analysis.get('confidence', '')).strip().upper() or None,
        'score':      parse_score(analysis.get('score')),
        'model':      analysis.get('model'),
        'price':      price,
        'atr':        round(atr, 6) if atr else None,
        'entry':      parse_num(analysis.get('entry')),
        'stop':       stop,
        't1':         t1,
        't2':         t2,
    }


def score_record(rec, candles):
    """Fill in any horizon that can now be scored. Returns True if anything changed."""
    idx = next((i for i, c in enumerate(candles) if c['date'] == rec['date']), None)
    if idx is None:
        return False
    changed = False
    for h in HORIZONS:
        key = f'h{h}'
        if rec.get(key) is None:
            result = score_horizon(rec, candles, idx, h)
            if result is not None:
                rec[key] = result
                changed = True
    for h in HORIZONS:
        rec.setdefault(f'h{h}', None)
    return changed


def upsert(records, new):
    """Insert a record by date; a same-date record that is not yet scored is replaced by the newer call."""
    for i, old in enumerate(records):
        if old['date'] == new['date']:
            if old.get('h1') is None and old.get('h5') is None:
                records[i] = new
            return
    records.append(new)
    records.sort(key=lambda r: r['date'])


# ── Writing ────────────────────────────────────────────────────────────────────

def dumps(data):
    lines = ['window.FORECAST_DATA = {',
             f'  "generated": "{data["generated"]}",',
             f'  "horizons": {json.dumps(list(HORIZONS))},',
             '  "assets": {']
    slugs = list(data['assets'])
    for i, slug in enumerate(slugs):
        recs = data['assets'][slug]
        lines.append(f'    "{slug}": [')
        for j, r in enumerate(recs):
            lines.append('      ' + json.dumps(r, separators=(',', ':')) + (',' if j < len(recs) - 1 else ''))
        lines.append('    ]' + (',' if i < len(slugs) - 1 else ''))
    lines += ['  }', '};', '']
    return '\n'.join(lines)


def load_store():
    existing = load_js(OUTPUT_JS) or {}
    assets = existing.get('assets', {})
    return {s: list(assets.get(s, [])) for s in SLUGS}


def save_store(assets):
    data = {'generated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'assets': assets}
    with open(OUTPUT_JS, 'w', encoding='utf-8') as f:
        f.write(dumps(data))


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    assets = load_store()
    added = scored = 0
    for slug in SLUGS:
        payload, candles = load_prices(slug)
        analysis = load_js(f'analysis-data-{slug}.js')
        if candles and analysis:
            seen = seen_from_payload(payload, analysis.get('date'))
            rec = make_record(analysis, candles, seen) if seen else None
            if rec:
                before = len(assets[slug])
                upsert(assets[slug], rec)
                added += len(assets[slug]) - before
        for rec in assets[slug]:
            if candles and score_record(rec, candles):
                scored += 1
        print(f'  {slug:7} {len(assets[slug]):4} calls stored')
    save_store(assets)
    print(f'\nWritten: {OUTPUT_JS}  (+{added} new calls, {scored} records newly scored)')
    print('Done.')


if __name__ == '__main__':
    if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf-8-sig'):
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    main()
