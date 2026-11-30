#!/usr/bin/env python3
"""
Economic Calendar Fetcher
Source: Forex Factory JSON (no key needed), this week + next week.
(A second source, Twelve Data /economic_calendar, was removed 2026-11-30: it
returned 404 on every run and used one of the free plan's 8 calls a minute. #20)

Events are deduplicated. Filters for USD, GBP, EUR, JPY high-impact only.
Writes calendar-data.js → window.CALENDAR_DATA = { generated, events: [...] }

Usage:
    python update_calendar.py

Requires:
    pip install requests python-dotenv
"""

import sys
import json
import requests
from datetime import datetime, timezone, timedelta

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

if sys.stdout.encoding and sys.stdout.encoding.lower() not in ('utf-8', 'utf-8-sig'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

OUTPUT_JS = 'calendar-data.js'

RELEVANT_CURRENCIES = {'USD', 'GBP', 'EUR', 'JPY'}

FF_URLS = [
    'https://nfs.faireconomy.media/ff_calendar_thisweek.json',
    'https://nfs.faireconomy.media/ff_calendar_nextweek.json',
]


# ── Forex Factory source ────────────────────────────────────────────────────────

def fetch_ff():
    """Fetch this week + next week from the Forex Factory JSON feed."""
    events = []
    for url in FF_URLS:
        try:
            resp = requests.get(url, timeout=15)
            resp.raise_for_status()
            raw = resp.json()
        except requests.HTTPError as e:
            if 'nextweek' in url and e.response is not None and e.response.status_code == 404:
                # 404 on every run since at least 2026-09-22 (#21, #26): only this week shows
                print("  FF next-week file not published (404) - calendar shows this week only")
            else:
                print(f"  FF fetch failed ({url}): {e}")
            continue
        except Exception as e:
            print(f"  FF fetch failed ({url}): {e}")
            continue

        for e in raw:
            currency = str(e.get('country', '')).upper()
            if currency not in RELEVANT_CURRENCIES:
                continue

            impact = str(e.get('impact', '')).lower()
            if impact != 'high':
                continue

            # FF date is ISO 8601 in New York time, e.g. "2026-06-05T08:30:00-04:00".
            # Convert to UTC before storing (that example becomes 12:30 UTC; 13:30
            # in US winter time), because the page labels these times UTC (#28).
            raw_date = str(e.get('date', ''))
            try:
                dt = datetime.fromisoformat(raw_date)
                if dt.tzinfo is not None:
                    dt = dt.astimezone(timezone.utc)
                event_date = dt.strftime('%Y-%m-%d')
                event_time = dt.strftime('%H:%M')
            except Exception:
                event_date = raw_date[:10] if len(raw_date) >= 10 else raw_date
                event_time = ''

            events.append({
                'date':     event_date,
                'time':     event_time,
                'currency': currency,
                'event':    str(e.get('title', '')),
                'impact':   'high',
                'forecast': str(e.get('forecast', '')),
                'previous': str(e.get('previous', '')),
                'actual':   str(e.get('actual', '')),
                'source':   'ff',
            })

    print(f"  Forex Factory: {len(events)} high-impact {'/'.join(sorted(RELEVANT_CURRENCIES))} events")
    return events


# ── Sort + deduplicate ──────────────────────────────────────────────────────────

def _dedup_key(e):
    """Normalise event name for deduplication: lowercase, strip punctuation."""
    name = e['event'].lower()
    for ch in '()[].,\'-/':
        name = name.replace(ch, ' ')
    name = ' '.join(name.split())  # collapse whitespace
    return (e['date'], e['currency'], name[:40])


def tidy_events(events):
    """Drop duplicates by (date, currency, normalised title prefix), sort by date and time."""
    seen = set()
    out = []
    for e in events:
        k = _dedup_key(e)
        if k in seen:
            continue
        seen.add(k)
        e.pop('source', None)  # internal key, not written out
        out.append(e)
    out.sort(key=lambda x: (x['date'], x['time']))
    return out


# ── Filter to this week + next ───────────────────────────────────────────────────────

def filter_window(events):
    today = datetime.now(timezone.utc).date()
    today_str = str(today)

    # Window: Monday of current week → Sunday of next week
    # This avoids the Thursday problem where current-week events are "past"
    # and next-week events aren't published yet, leaving 0 results.
    monday_this_week = today - timedelta(days=today.weekday())  # weekday(): Mon=0
    sunday_next_week = monday_this_week + timedelta(days=13)
    start_str = str(monday_this_week)
    end_str   = str(sunday_next_week)

    filtered = [e for e in events if start_str <= e['date'] <= end_str]

    for e in filtered:
        e['today'] = (e['date'] == today_str)
        e['past']  = (e['date'] < today_str)

    return filtered


# ── Main ────────────────────────────────────────────────────────────────────────

def main():
    print("Fetching economic calendar (Forex Factory) ...")

    events = filter_window(tidy_events(fetch_ff()))

    payload = {
        'generated': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'events':    events,
    }

    js = f"window.CALENDAR_DATA = {json.dumps(payload, indent=2)};\n"
    with open(OUTPUT_JS, 'w', encoding='utf-8') as f:
        f.write(js)
    print(f"\n  Written: {OUTPUT_JS}  ({len(events)} events, this week and next)")

    today_events = [e for e in events if e.get('today')]
    if today_events:
        print(f"\n  ⚠  TODAY'S HIGH-IMPACT EVENTS:")
        for e in today_events:
            print(f"     {e['time']} UTC  {e['currency']}  {e['event']}")
    else:
        print("  No high-impact events today.")

    print("\nDone.")


if __name__ == '__main__':
    main()
