# Back-test phase 1: turning points and signal timing (#18)

Generated 2026-11-30 23:29 UTC by `Trading/backtest_turns.py`. Prices only; news is phase 2.

## How to read this

- **Turning point:** a low once price then rose 3× ATR(14) above it, a high once it fell 3× ATR below it. These are the best buy (lows) and sell (highs) points in hindsight; nobody can know one is a turn on the day.
- **Signal:** a day the dashboard would have scored 5+ (WATCH or better), recomputed with only the candles known that day, with a bullish or bearish lean. Back-to-back signal days in one direction count once, dated by the first day.
- **Caught:** a signal in the right direction started between 10 trading days before and 5 after the turn. **Lag** is in trading days; negative means early (price kept going against it first).
- **Caveats:** under a year of data (git history, Feb–Nov 2026 for most, Aug–Nov for USD/JPY); weekend candles removed; the 10-day window is generous, so a "catch" can be luck, and lows and highs are only known afterwards. This shows how the score lines up with turns, not that it predicts them.

## Summary

| Asset | Period | Days | Turns | Caught | By chance | Median lag | Signals | Signals with no turn nearby |
|---|---|---|---|---|---|---|---|---|
| GBP/USD | 2026-04-16 – 2026-11-30 | 163 | 7 | 6 of 7 | 76% | -2 | 28 | 15 of 28 |
| EUR/USD | 2026-05-13 – 2026-11-30 | 144 | 2 | 2 of 2 | 79% | -8 | 27 | 21 of 27 |
| USD/JPY | 2026-10-12 – 2026-11-30 | 36 | 1 | 1 of 1 | 90% | -6 | 9 | 7 of 9 |
| Gold | 2026-04-17 – 2026-11-30 | 162 | 7 | 5 of 7 | 67% | -7 | 28 | 19 of 28 |
| Silver (SLV) | 2026-03-31 – 2026-11-30 | 169 | 5 | 4 of 5 | 58% | +0 | 18 | 12 of 18 |
| SPX (SPY) | 2026-03-05 – 2026-11-30 | 187 | 11 | 8 of 11 | 74% | -3 | 28 | 16 of 28 |
| WTI (USO) | 2026-03-31 – 2026-11-30 | 169 | 11 | 9 of 11 | 63% | +0 | 20 | 6 of 20 |

**All assets:** 35 of 44 turning points had a matching signal nearby (80%). If the same signals had landed on random days, about 69% would have been 'caught' anyway, because signals are frequent and the window is wide. 96 of 158 signals (61%) had no turn of their direction nearby.

"By chance" = the average catch rate when every signal is moved by the same random number of days (wrapping round the period), over 500 tries. Catching clearly more than that would suggest the score sees turns coming; about the same means it does not, on this data.

## GBP/USD

2026-04-16 to 2026-11-30, 163 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-05-01 | High (sell) | 1.36575 | 2026-04-29 | -2 |
| 2026-06-24 | Low (buy) | 1.31416 | 2026-06-26 | +2 |
| 2026-07-15 | High (sell) | 1.35583 | 2026-07-13 | -2 |
| 2026-07-28 | Low (buy) | 1.32733 | 2026-07-29 | +1 |
| 2026-08-21 | High (sell) | 1.36752 | 2026-08-12 | -7 |
| 2026-10-14 | Low (buy) | 1.31382 | none | — |
| 2026-11-04 | High (sell) | 1.35023 | 2026-10-23 | -8 |

Biggest swing: down 3.9% from 2026-08-21 to 2026-10-14 (38 trading days).

## EUR/USD

2026-05-13 to 2026-11-30, 144 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-06-24 | Low (buy) | 1.13239 | 2026-06-12 | -8 |
| 2026-08-20 | High (sell) | 1.17109 | 2026-08-06 | -10 |

Biggest swing: up 3.4% from 2026-06-24 to 2026-08-20 (41 trading days).

## USD/JPY

2026-10-12 to 2026-11-30, 36 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-10-23 | Low (buy) | 156.07 | 2026-10-15 | -6 |

## Gold

2026-04-17 to 2026-11-30, 162 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-04-17 | High (sell) | 4,887.93 | 2026-04-24 | +5 |
| 2026-06-11 | Low (buy) | 4,023.50 | 2026-05-28 | -10 |
| 2026-06-17 | High (sell) | 4,383.62 | none | — |
| 2026-06-30 | Low (buy) | 3,944.23 | 2026-07-02 | +2 |
| 2026-08-25 | High (sell) | 4,697.66 | 2026-08-13 | -8 |
| 2026-11-02 | Low (buy) | 3,866.02 | none | — |
| 2026-11-10 | High (sell) | 4,149.01 | 2026-10-30 | -7 |

Biggest swing: up 19.1% from 2026-06-30 to 2026-08-25 (40 trading days).

## Silver (SLV)

2026-03-31 to 2026-11-30, 169 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-04-17 | High (sell) | 75.16 | none | — |
| 2026-04-29 | Low (buy) | 64.13 | 2026-04-24 | -3 |
| 2026-05-13 | High (sell) | 80.86 | 2026-05-06 | -5 |
| 2026-07-17 | Low (buy) | 49.61 | 2026-07-23 | +4 |
| 2026-08-28 | High (sell) | 64.31 | 2026-08-28 | +0 |

Biggest swing: down 38.6% from 2026-05-13 to 2026-07-17 (44 trading days).

## SPX (SPY)

2026-03-05 to 2026-11-30, 187 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-03-30 | Low (buy) | 629.28 | 2026-03-25 | -3 |
| 2026-06-02 | High (sell) | 760.40 | 2026-05-27 | -4 |
| 2026-06-09 | Low (buy) | 722.59 | none | — |
| 2026-06-15 | High (sell) | 756.68 | none | — |
| 2026-06-26 | Low (buy) | 716.58 | 2026-06-29 | +1 |
| 2026-07-15 | High (sell) | 755.58 | 2026-07-08 | -5 |
| 2026-07-29 | Low (buy) | 729.10 | none | — |
| 2026-08-13 | High (sell) | 779.37 | 2026-08-11 | -2 |
| 2026-09-16 | Low (buy) | 749.60 | 2026-09-17 | +1 |
| 2026-10-06 | High (sell) | 781.62 | 2026-09-28 | -6 |
| 2026-11-20 | Low (buy) | 686.75 | 2026-11-09 | -9 |

Biggest swing: up 20.8% from 2026-03-30 to 2026-06-02 (44 trading days).

## WTI (USO)

2026-03-31 to 2026-11-30, 169 trading days scored.

| Turning point | Type | Price | Signal | Lag (days) |
|---|---|---|---|---|
| 2026-04-07 | High (sell) | 143.98 | 2026-04-01 | -3 |
| 2026-04-17 | Low (buy) | 110.35 | 2026-04-16 | -1 |
| 2026-04-29 | High (sell) | 151.63 | 2026-05-01 | +2 |
| 2026-05-07 | Low (buy) | 127.38 | none | — |
| 2026-05-18 | High (sell) | 154.08 | 2026-05-05 | -9 |
| 2026-07-02 | Low (buy) | 102.42 | 2026-06-18 | -9 |
| 2026-07-23 | High (sell) | 142.33 | 2026-07-27 | +2 |
| 2026-08-05 | Low (buy) | 113.86 | none | — |
| 2026-09-15 | High (sell) | 163.35 | 2026-09-18 | +3 |
| 2026-10-06 | Low (buy) | 141.76 | 2026-10-08 | +2 |
| 2026-10-30 | High (sell) | 171.82 | 2026-10-30 | +0 |

Biggest swing: up 43.5% from 2026-08-05 to 2026-09-15 (28 trading days).

