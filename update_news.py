#!/usr/bin/env python3
"""
News Fetcher — Yahoo Finance RSS (no API key required)
Fetches the latest 8 news headlines for each tracked asset.
Writes news-data.js → window.NEWS_DATA = { generated, assets: { slug: [...] }, trump: [...] }

Each article: { title, url, time_published, source, summary }
`trump` (#13): headlines mentioning Trump from every feed fetched (all items,
not just the 8 shown per asset), kept for TRUMP_DAYS days; each also has
`feeds`: the asset slugs / extra tickers whose feed carried it.

Usage:
    python update_news.py
"""

import re
import sys
import json
from datetime import timedelta
import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf-8-sig'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OUTPUT_JS = 'news-data.js'
LIMIT     = 8

# Headlines mentioning Trump (#13): media coverage, not his own posts
TRUMP_RE    = re.compile(r'\btrump\b', re.I)   # whole word: not "trumpet"; "Trump's" still matches
TRUMP_DAYS  = 14
TRUMP_MAX   = 20
# Broad market feeds scanned only for Trump headlines (not shown per asset).
# Not verified to return headlines; an empty feed is harmless.
EXTRA_FEEDS = [
    {'ticker': '^GSPC',    'label': 'S&P 500 index'},
    {'ticker': 'DX-Y.NYB', 'label': 'US dollar index'},
    {'ticker': 'CL=F',     'label': 'Crude oil futures'},
]

ASSETS = [
    {'slug': 'gbpusd', 'ticker': 'GBPUSD=X', 'label': 'GBP/USD'},
    {'slug': 'eurusd', 'ticker': 'EURUSD=X', 'label': 'EUR/USD'},
    {'slug': 'usdjpy', 'ticker': 'JPY=X',    'label': 'USD/JPY'},
    # Gold: XAUUSD=X returned 0 headlines on every run since the switch to Yahoo
    # RSS (#19). Try gold futures first, then the GLD gold ETF if that is empty too.
    {'slug': 'xauusd', 'ticker': 'GC=F',     'label': 'XAU/USD', 'fallback': ['GLD']},
    {'slug': 'xagusd', 'ticker': 'SLV',       'label': 'Silver'},
    {'slug': 'spx',    'ticker': 'SPY',        'label': 'SPX'},
    {'slug': 'oil',    'ticker': 'USO',        'label': 'WTI Crude Oil'},
]

RSS_URL = 'https://feeds.finance.yahoo.com/rss/2.0/headline?s={ticker}&region=US&lang=en-US'

HEADERS = {'User-Agent': 'Mozilla/5.0 (compatible; swingtrading-bot/1.0)'}


def fetch_news(ticker, label):
    url = RSS_URL.format(ticker=ticker)
    print(f'  Fetching news for {label} ({ticker}) ...')
    try:
        resp = requests.get(url, headers=HEADERS, timeout=20)
        resp.raise_for_status()
    except Exception as e:
        print(f'    Failed: {e}')
        return []

    try:
        root = ET.fromstring(resp.content)
    except ET.ParseError as e:
        print(f'    XML parse error: {e}')
        return []

    items = root.findall('./channel/item')
    articles = []
    for item in items:
        title   = (item.findtext('title')       or '').strip()
        link    = (item.findtext('link')        or '').strip()
        pub     = (item.findtext('pubDate')     or '').strip()
        summary = (item.findtext('description') or '').strip()

        # Strip HTML tags from summary
        summary = re.sub(r'<[^>]+>', '', summary)[:300].strip()

        # Normalise pubDate (RFC 2822) → "YYYY-MM-DD HH:MM"
        try:
            dt = parsedate_to_datetime(pub).astimezone(timezone.utc)
            display_time = dt.strftime('%Y-%m-%d %H:%M')
        except Exception:
            display_time = pub[:16]

        # Source: second-to-last segment of the link domain, or "Yahoo Finance"
        source = 'Yahoo Finance'
        try:
            from urllib.parse import urlparse
            host = urlparse(link).hostname or ''
            parts = [p for p in host.split('.') if p not in ('www', '')]
            if parts:
                source = parts[0].capitalize()
        except Exception:
            pass

        articles.append({
            'title':          title,
            'url':            link,
            'time_published': display_time,
            'source':         source,
            'summary':        summary,
        })

    print(f'    {len(articles)} articles fetched')
    return articles   # all items; callers show the first LIMIT


def load_previous_trump():
    """Trump headlines saved by the last run, so the list covers TRUMP_DAYS days."""
    try:
        with open(OUTPUT_JS, encoding='utf-8') as f:
            s = f.read()
        return json.loads(s[s.index('{'):s.rindex('}') + 1]).get('trump', []) or []
    except Exception:
        return []


def mentions_trump(a):
    return bool(TRUMP_RE.search(a.get('title', '') + ' ' + a.get('summary', '')))


def merge_trump(previous, found, now):
    """Union of old and new matches by url (or title), newest first, last TRUMP_DAYS days."""
    cutoff = (now - timedelta(days=TRUMP_DAYS)).strftime('%Y-%m-%d %H:%M')
    by_key = {}
    for a in previous + found:
        key = a.get('url') or a.get('title')
        if key in by_key:
            feeds = by_key[key].setdefault('feeds', [])
            for f in a.get('feeds', []):
                if f not in feeds:
                    feeds.append(f)
        else:
            by_key[key] = dict(a, feeds=list(a.get('feeds', [])))
    kept = [a for a in by_key.values() if a.get('time_published', '') >= cutoff]
    kept.sort(key=lambda a: a.get('time_published', ''), reverse=True)
    return kept[:TRUMP_MAX]


def main():
    now = datetime.now(timezone.utc)
    previous_trump = load_previous_trump()
    assets = {}
    trump_found = []
    for asset in ASSETS:
        articles = fetch_news(asset['ticker'], asset['label'])
        for alt in asset.get('fallback', []):
            if articles:
                break
            print(f"    0 headlines for {asset['ticker']}, trying {alt}")
            articles = fetch_news(alt, asset['label'])
        trump_found += [dict(a, feeds=[asset['slug']]) for a in articles if mentions_trump(a)]
        assets[asset['slug']] = articles[:LIMIT]

    for feed in EXTRA_FEEDS:
        articles = fetch_news(feed['ticker'], feed['label'])
        trump_found += [dict(a, feeds=[feed['ticker']]) for a in articles if mentions_trump(a)]

    trump = merge_trump(previous_trump, trump_found, now)
    print(f'\n  Trump headlines: {len(trump_found)} found today, {len(trump)} kept (last {TRUMP_DAYS} days)')

    payload = {
        'generated': now.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'assets':    assets,
        'trump':     trump,
    }

    js = f'window.NEWS_DATA = {json.dumps(payload, indent=2)};\n'
    with open(OUTPUT_JS, 'w', encoding='utf-8') as f:
        f.write(js)

    total = sum(len(v) for v in assets.values())  # Trump list counted separately above
    print(f'\nWritten: {OUTPUT_JS}  ({total} articles total)')
    print('Done.')


if __name__ == '__main__':
    main()
