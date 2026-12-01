#!/usr/bin/env python3
"""
Unusual options activity (#16) — small first version for SPY, USO and SLV.

Source: CBOE's free delayed option quotes (no API key), one JSON file per ticker:
    https://cdn.cboe.com/api/global/delayed_quotes/options/{TICKER}.json
Run before the US open, the volumes are the previous session's totals.

A contract is flagged when that day's volume is more than VOL_OI_RATIO x its open
interest (open interest is yesterday's count of open contracts, so volume far
above it means mostly new positions), volume is at least MIN_VOLUME, and the
premium traded (volume x price x 100) is at least the ticker's MIN_PREMIUM.

What this can NOT tell you: who traded, or whether they bought or sold. A big
call print can be someone selling calls. It is a list of where size went.

Writes options-data.js → window.OPTIONS_DATA = {
    generated, source, rule, tickers: { SPY: { ok, price, as_of, contracts,
    flagged: [...], flagged_call_premium, flagged_put_premium, error? } } }

Usage:
    python update_options.py
"""

import re
import sys
import json
import requests
from datetime import datetime, timezone, date, timedelta

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf-8-sig'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OUTPUT_JS = 'options-data.js'
# The first live run (1 Dec 2026) got 403 Forbidden: cdn.cboe.com now redirects to
# cdn-api.cboe.com, which refused our bot User-Agent (#29). Ask the way CBOE's own
# web page does: browser identity, JSON accept, cboe.com as referrer/origin.
URLS = [
    'https://cdn-api.cboe.com/api/global/delayed_quotes/options/{ticker}.json',
    'https://cdn.cboe.com/api/global/delayed_quotes/options/{ticker}.json',
]
HEADERS = {
    'User-Agent': ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
                   '(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'),
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-GB,en;q=0.9',
    'Referer': 'https://www.cboe.com/',
    'Origin': 'https://www.cboe.com',
}

VOL_OI_RATIO     = 3
MIN_VOLUME        = 500
TOP_N             = 10
EXPIRY_SKIP_DAYS  = 7   # skip contracts expiring within this many calendar days (#30)
TICKERS = {
    # ticker: (dashboard asset slug, minimum premium in USD)
    'SPY': ('spx',    1_000_000),
    'USO': ('oil',      100_000),
    'SLV': ('xagusd',   100_000),
}

# OCC option symbol: root + YYMMDD + C/P + strike x 1000 (8 digits)
OCC_RE = re.compile(r'^(?P<root>[A-Z.]+?)(?P<yymmdd>\d{6})(?P<cp>[CP])(?P<strike>\d{8})$')


def num(v):
    try:
        f = float(v)
        return f if f == f else None   # drop NaN
    except (TypeError, ValueError):
        return None


def parse_occ(symbol):
    m = OCC_RE.match((symbol or '').strip().replace(' ', ''))
    if not m:
        return None
    y, mo, d = m.group('yymmdd')[:2], m.group('yymmdd')[2:4], m.group('yymmdd')[4:]
    try:
        expiry = date(2000 + int(y), int(mo), int(d))
    except ValueError:
        return None
    return {'expiry': expiry.isoformat(), 'type': 'call' if m.group('cp') == 'C' else 'put',
            'strike': int(m.group('strike')) / 1000}


def contract_price(o):
    """Last trade price, else the bid/ask midpoint."""
    last = num(o.get('last_trade_price'))
    if last and last > 0:
        return last
    bid, ask = num(o.get('bid')), num(o.get('ask'))
    if bid is not None and ask is not None and ask > 0:
        return (bid + ask) / 2
    return None


def scan(payload, min_premium, today=None):
    """Return (summary, flagged) from one CBOE payload."""
    data = payload.get('data') or {}
    options = data.get('options') or []
    today_dt = (date.fromisoformat(today) if today else datetime.now(timezone.utc).date())
    today = today_dt.isoformat()
    min_expiry = (today_dt + timedelta(days=EXPIRY_SKIP_DAYS)).isoformat()
    flagged = []
    for o in options:
        c = parse_occ(o.get('option'))
        vol = num(o.get('volume')) or 0
        oi = num(o.get('open_interest')) or 0
        px = contract_price(o)
        if not c or px is None or vol < MIN_VOLUME:
            continue
        if c['expiry'] < today:
            continue
        if c['expiry'] <= min_expiry:   # skip same-week / near-expiry contracts (#30)
            continue
        if oi > 0 and vol <= VOL_OI_RATIO * oi:
            continue
        premium = vol * px * 100
        if premium < min_premium:
            continue
        flagged.append(dict(c, volume=int(vol), open_interest=int(oi),
                            ratio=None if oi == 0 else round(vol / oi, 1),
                            price=round(px, 2), premium=round(premium),
                            iv=num(o.get('iv'))))
    flagged.sort(key=lambda x: -x['premium'])
    summary = {
        'price':     num(data.get('current_price')) or num(data.get('close')),
        'as_of':     payload.get('timestamp') or data.get('last_trade_time'),
        'contracts': len(options),
        'flagged_count':        len(flagged),
        'flagged_call_premium': sum(x['premium'] for x in flagged if x['type'] == 'call'),
        'flagged_put_premium':  sum(x['premium'] for x in flagged if x['type'] == 'put'),
    }
    return summary, flagged[:TOP_N]


def fetch(ticker):
    """Try each CBOE address in turn; raise the last error if none works."""
    last = None
    for url in URLS:
        try:
            resp = requests.get(url.format(ticker=ticker), headers=HEADERS, timeout=30)
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            print(f'    {url.split("/")[2]}: {e.__class__.__name__}: {str(e)[:120]}')
            last = e
    raise last


def main():
    out = {}
    for ticker, (slug, min_premium) in TICKERS.items():
        print(f'  {ticker}: fetching CBOE delayed option chain ...')
        try:
            summary, flagged = scan(fetch(ticker), min_premium)
        except Exception as e:
            print(f'    failed: {e}')
            out[ticker] = {'ok': False, 'slug': slug, 'error': str(e)[:200]}
            continue
        out[ticker] = dict(summary, ok=True, slug=slug, min_premium=min_premium, flagged=flagged)
        print(f"    {summary['contracts']} contracts, {summary['flagged_count']} flagged")

    payload = {
        'generated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'source':    'CBOE delayed quotes (previous session totals)',
        'rule':      {'vol_oi_ratio': VOL_OI_RATIO, 'min_volume': MIN_VOLUME,
                      'expiry_skip_days': EXPIRY_SKIP_DAYS},
        'tickers':   out,
    }
    with open(OUTPUT_JS, 'w', encoding='utf-8') as f:
        f.write(f'window.OPTIONS_DATA = {json.dumps(payload, indent=2)};\n')
    print(f'  Written: {OUTPUT_JS}')


if __name__ == '__main__':
    main()
