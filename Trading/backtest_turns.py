#!/usr/bin/env python3
"""
Back-test, phase 1 (#18): turning points and how the dashboard's own signals timed them.
Prices only; news comes in a later phase.

Data: every daily candle ever committed in the price files (git history, newer
commits override older), Saturday/Sunday candles dropped (#25). That reaches back
to Feb 2026 for most assets, Aug 2026 for USD/JPY; not a full year.

1. Turning points ("zigzag"): a low counts once price has risen TURN_ATR x ATR(14)
   above it, a high once price has fallen TURN_ATR x ATR below it. The best buy and
   sell points in hindsight are these lows and highs.
2. Signals: for every day, the dashboard's score is recomputed from the candles up to
   that day only (update_prices.py's own functions: patterns over the last 5 candles,
   RSI 14, RSI divergence, MACD histogram). A signal is a day scoring >= SIGNAL_SCORE
   (the dashboard's WATCH level). Its direction comes from its parts: bullish patterns,
   RSI < 30 and bullish divergence count up; bearish ones count down; a tie has no
   direction and is ignored. Consecutive signal days in the same direction are one
   episode, dated by its first day.
3. Timing: a low is "caught" if a bullish episode starts between WINDOW_BEFORE trading
   days before and WINDOW_AFTER after it (a high: bearish). Lag is in trading days,
   negative = early (price still went further against it first).
   Episodes with no turn of their direction in that window are "no turn nearby".

Needs a full clone (git fetch --unshallow). Writes Trading/backtest-turns.md.
Usage:  python Trading/backtest_turns.py
"""

import os
import sys
import datetime as dt

import random

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..'))
os.chdir(os.path.join(HERE, '..'))

import backfill_forecasts as bf    # noqa: E402  git-history candle union
import update_prices as up         # noqa: E402  the dashboard's own indicator/score code

TURN_ATR      = 3.0
SIGNAL_SCORE  = 5
WINDOW_BEFORE = 10
WINDOW_AFTER  = 5
WARMUP        = 35   # candles before scoring starts (MACD 26 + signal 9)
OUT_MD        = os.path.join('Trading', 'backtest-turns.md')
SHIFTS        = 500  # random shifts for the chance baseline

ASSETS = [('gbpusd', 'GBP/USD'), ('eurusd', 'EUR/USD'), ('usdjpy', 'USD/JPY'), ('xauusd', 'Gold'),
          ('xagusd', 'Silver (SLV)'), ('spx', 'SPX (SPY)'), ('oil', 'WTI (USO)')]


def load(slug):
    _, candles = bf.prices_history(slug)
    rows = [c for c in candles if dt.date.fromisoformat(c['date']).weekday() < 5]
    df = pd.DataFrame(rows)
    df['datetime'] = pd.to_datetime(df['date'])
    df[['open', 'high', 'low', 'close']] = df[['open', 'high', 'low', 'close']].astype(float)
    return up.add_indicators(df.sort_values('datetime').reset_index(drop=True))


def zigzag(df, k=TURN_ATR):
    """[(index, 'low'|'high', price)] confirmed turning points, alternating."""
    turns = []
    trend = None                     # 'up' after a confirmed low, 'down' after a confirmed high
    hi_i = lo_i = 0
    for i in range(1, len(df)):
        atr = df['atr'].iloc[i]
        if df['high'].iloc[i] > df['high'].iloc[hi_i]:
            hi_i = i
        if df['low'].iloc[i] < df['low'].iloc[lo_i]:
            lo_i = i
        if trend != 'up' and df['high'].iloc[i] - df['low'].iloc[lo_i] >= k * atr and i > lo_i:
            turns.append((lo_i, 'low', df['low'].iloc[lo_i]))
            trend, hi_i = 'up', i
        elif trend != 'down' and df['high'].iloc[hi_i] - df['low'].iloc[i] >= k * atr and i > hi_i:
            turns.append((hi_i, 'high', df['high'].iloc[hi_i]))
            trend, lo_i = 'down', i
    return turns


def day_signal(sub):
    """(score, direction) for the last day of `sub`, as the dashboard would have shown it."""
    patterns = up.detect_patterns(sub)
    rsi = float(sub['rsi'].iloc[-1])
    div = up.detect_rsi_divergence(sub)
    score, _ = up.score_setup(rsi, patterns, div, sub['macd_hist'].tail(3))
    lean = 0
    for p in patterns:
        s = p['signal'].upper()
        lean += 1 if 'BULL' in s else -1 if 'BEAR' in s else 0
    lean += 1 if rsi < 30 else -1 if rsi > 70 else 0
    lean += 1 if div == 'BULLISH' else -1 if div == 'BEARISH' else 0
    return score, (1 if lean > 0 else -1 if lean < 0 else 0)


def episodes(df):
    """[(start index, direction, max score)] for runs of signal days in one direction."""
    out, prev = [], 0
    for i in range(WARMUP, len(df)):
        score, d = day_signal(df.iloc[:i + 1])
        d = d if score >= SIGNAL_SCORE else 0
        if d and d == prev:
            s, dd, best = out[-1]
            out[-1] = (s, dd, max(best, score))
        elif d:
            out.append((i, d, score))
        prev = d
    return out


def caught_count(turns, eps):
    return sum(1 for idx, kind, _ in turns if any(
        e[1] == (1 if kind == 'low' else -1) and idx - WINDOW_BEFORE <= e[0] <= idx + WINDOW_AFTER for e in eps))


def chance(turns, eps, lo, hi, rng):
    """Average share of turns 'caught' if the same signals fell at random: each run
    moves every signal by one random offset, wrapping round the scored period."""
    if not turns or not eps:
        return None
    span, total = hi - lo, 0
    for _ in range(SHIFTS):
        off = rng.randrange(span)
        total += caught_count(turns, [(lo + (e[0] - lo + off) % span, e[1], e[2]) for e in eps])
    return total / SHIFTS / len(turns)


def analyse(slug, label):
    df = load(slug)
    turns = [t for t in zigzag(df) if t[0] >= WARMUP]
    eps = episodes(df)
    rows, used = [], set()
    for idx, kind, price in turns:
        want = 1 if kind == 'low' else -1
        near = [e for e in eps if e[1] == want and idx - WINDOW_BEFORE <= e[0] <= idx + WINDOW_AFTER]
        first = min(near, key=lambda e: e[0]) if near else None
        if first:
            used.add(first[0])
        rows.append({'date': df['date'].iloc[idx], 'kind': kind, 'price': price,
                     'lag': None if not first else first[0] - idx,
                     'signal_date': None if not first else df['date'].iloc[first[0]]})
    # moves between consecutive turns, in ATR and %
    moves = []
    for (i1, k1, p1), (i2, k2, p2) in zip(turns, turns[1:]):
        moves.append({'from': df['date'].iloc[i1], 'to': df['date'].iloc[i2], 'days': i2 - i1,
                      'pct': (p2 - p1) / p1 * 100, 'up': k1 == 'low'})
    lonely = [e for e in eps if not any(
        (1 if k == 'low' else -1) == e[1] and i - WINDOW_BEFORE <= e[0] <= i + WINDOW_AFTER for i, k, _ in turns)]
    base = chance(turns, eps, WARMUP, len(df), random.Random(18))
    return {'slug': slug, 'label': label, 'df': df, 'turns': rows, 'episodes': eps, 'lonely': lonely, 'chance': base,
            'moves': moves, 'start': df['date'].iloc[WARMUP], 'end': df['date'].iloc[-1], 'days': len(df) - WARMUP}


def fmt_price(label, p):
    return f'{p:,.2f}' if p >= 20 else f'{p:.5f}' if p < 2 else f'{p:.3f}'


def report(results):
    L = ['# Back-test phase 1: turning points and signal timing (#18)', '',
         f'Generated {dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC by `Trading/backtest_turns.py`. Prices only; news is phase 2.', '',
         '## How to read this', '',
         f'- **Turning point:** a low once price then rose {TURN_ATR:g}× ATR(14) above it, a high once it fell {TURN_ATR:g}× ATR below it. These are the best buy (lows) and sell (highs) points in hindsight; nobody can know one is a turn on the day.',
         f'- **Signal:** a day the dashboard would have scored {SIGNAL_SCORE}+ (WATCH or better), recomputed with only the candles known that day, with a bullish or bearish lean. Back-to-back signal days in one direction count once, dated by the first day.',
         f'- **Caught:** a signal in the right direction started between {WINDOW_BEFORE} trading days before and {WINDOW_AFTER} after the turn. **Lag** is in trading days; negative means early (price kept going against it first).',
         '- **Caveats:** under a year of data (git history, Feb–Nov 2026 for most, Aug–Nov for USD/JPY); weekend candles removed; the 10-day window is generous, so a "catch" can be luck, and lows and highs are only known afterwards. This shows how the score lines up with turns, not that it predicts them.', '',
         '## Summary', '',
         '| Asset | Period | Days | Turns | Caught | By chance | Median lag | Signals | Signals with no turn nearby |',
         '|---|---|---|---|---|---|---|---|---|']
    tot = {'turns': 0, 'caught': 0, 'eps': 0, 'lonely': 0}
    for r in results:
        caught = [t for t in r['turns'] if t['lag'] is not None]
        lags = sorted(t['lag'] for t in caught)
        med = lags[len(lags) // 2] if lags else None
        ch = '—' if r['chance'] is None else f"{r['chance']:.0%}"
        L.append(f"| {r['label']} | {r['start']} – {r['end']} | {r['days']} | {len(r['turns'])} | {len(caught)} of {len(r['turns'])} | {ch} | "
                 f"{'—' if med is None else f'{med:+d}'} | {len(r['episodes'])} | {len(r['lonely'])} of {len(r['episodes'])} |")
        tot['turns'] += len(r['turns']); tot['caught'] += len(caught); tot['eps'] += len(r['episodes']); tot['lonely'] += len(r['lonely'])
        if r['chance'] is not None:
            tot['chance'] = tot.get('chance', 0) + r['chance'] * len(r['turns'])
    L += ['', f"**All assets:** {tot['caught']} of {tot['turns']} turning points had a matching signal nearby "
          f"({tot['caught'] / max(tot['turns'], 1):.0%}). If the same signals had landed on random days, about "
          f"{tot.get('chance', 0) / max(tot['turns'], 1):.0%} would have been 'caught' anyway, because signals are frequent and the window is wide. "
          f"{tot['lonely']} of {tot['eps']} signals ({tot['lonely'] / max(tot['eps'], 1):.0%}) had no turn of their direction nearby.", '',
          '"By chance" = the average catch rate when every signal is moved by the same random number of days '
          f'(wrapping round the period), over {SHIFTS} tries. Catching clearly more than that would suggest the score sees turns coming; '
          'about the same means it does not, on this data.', '']
    for r in results:
        L += [f"## {r['label']}", '', f"{r['start']} to {r['end']}, {r['days']} trading days scored.", '']
        if r['turns']:
            L += ['| Turning point | Type | Price | Signal | Lag (days) |', '|---|---|---|---|---|']
            for t in r['turns']:
                kind = 'Low (buy)' if t['kind'] == 'low' else 'High (sell)'
                lag = '—' if t['lag'] is None else f"{t['lag']:+d}"
                L.append(f"| {t['date']} | {kind} | {fmt_price(r['label'], t['price'])} | {t['signal_date'] or 'none'} | {lag} |")
            L.append('')
        if r['moves']:
            big = max(r['moves'], key=lambda m: abs(m['pct']))
            L.append(f"Biggest swing: {'up' if big['up'] else 'down'} {abs(big['pct']):.1f}% from {big['from']} to {big['to']} ({big['days']} trading days).")
            L.append('')
    return '\n'.join(L) + '\n'


def main():
    results = []
    for slug, label in ASSETS:
        print(f'  {label} ...')
        results.append(analyse(slug, label))
    with open(OUT_MD, 'w', encoding='utf-8') as f:
        f.write(report(results))
    print(f'  Written: {OUT_MD}')


if __name__ == '__main__':
    main()
