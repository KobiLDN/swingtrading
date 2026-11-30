"""Hand-checked tests for the forward-test scoring rules.  Run: python -m unittest Trading/test_forecasts.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import update_forecasts as uf  # noqa: E402


def candle(date, o, h, l, c):
    return {'date': date, 'open': o, 'high': h, 'low': l, 'close': c}


def series(*closes_hl):
    """First candle is the call day (close 100). Each later tuple is (high, low, close)."""
    out = [candle('2026-01-01', 100, 101, 99, 100)]
    for i, (h, l, c) in enumerate(closes_hl, start=2):
        out.append(candle(f'2026-01-{i:02d}', 100, h, l, c))
    return out


def rec(decision, stop=None, t1=None, t2=None, atr=2.0):
    return {'date': '2026-01-01', 'decision': decision, 'price': 100.0, 'atr': atr, 'stop': stop, 't1': t1, 't2': t2}


class Scoring(unittest.TestCase):
    def test_buy_hits_target_next_day(self):
        c = series((104, 100, 103))
        r = uf.score_horizon(rec('BUY', 98, 103, 106), c, 0, 1)
        self.assertTrue(r['dir_ok']); self.assertTrue(r['t1']); self.assertFalse(r['stop'])
        self.assertFalse(r['t2']); self.assertEqual(r['first'], 't1'); self.assertEqual(r['move_pct'], 3.0)

    def test_buy_stopped_out(self):
        c = series((101, 97, 98))
        r = uf.score_horizon(rec('BUY', 98, 103), c, 0, 1)
        self.assertFalse(r['dir_ok']); self.assertTrue(r['stop']); self.assertEqual(r['first'], 'stop')

    def test_sell_hits_target(self):
        c = series((100.5, 96, 97))
        r = uf.score_horizon(rec('SELL', 102, 97), c, 0, 1)
        self.assertTrue(r['dir_ok']); self.assertTrue(r['t1']); self.assertEqual(r['first'], 't1')

    def test_sell_stopped_out(self):
        c = series((103, 100, 102))
        r = uf.score_horizon(rec('SELL', 102, 97), c, 0, 1)
        self.assertFalse(r['dir_ok']); self.assertEqual(r['first'], 'stop')

    def test_both_levels_in_one_candle_counts_as_stop(self):
        c = series((104, 96, 100))
        r = uf.score_horizon(rec('BUY', 98, 103), c, 0, 1)
        self.assertEqual(r['first'], 'stop'); self.assertTrue(r['ambiguous'])

    def test_target_first_then_stop_later_counts_as_target(self):
        c = series((104, 100, 103), (103, 96, 97))
        r = uf.score_horizon(rec('BUY', 98, 103), c, 0, 2)
        self.assertEqual(r['first'], 't1'); self.assertTrue(r['stop']); self.assertFalse(r['ambiguous'])

    def test_neither_level_touched(self):
        c = series((101, 99, 100.5))
        r = uf.score_horizon(rec('BUY', 98, 103), c, 0, 1)
        self.assertIsNone(r['first']); self.assertFalse(r['stop']); self.assertFalse(r['t1'])

    def test_unchanged_close_is_not_a_correct_direction(self):
        r = uf.score_horizon(rec('BUY', 98, 103), series((101, 99, 100)), 0, 1)
        self.assertFalse(r['dir_ok'])

    def test_horizon_not_available_yet(self):
        self.assertIsNone(uf.score_horizon(rec('BUY', 98, 103), series((101, 99, 100)), 0, 5))

    def test_five_day_uses_fifth_close(self):
        c = series((101, 99, 101), (102, 100, 102), (103, 101, 102), (103, 101, 99), (104, 100, 103))
        r = uf.score_horizon(rec('BUY', 90, 110), c, 0, 5)
        self.assertEqual(r['close'], 103); self.assertTrue(r['dir_ok'])

    def test_wait_not_scored_but_big_move_flagged(self):
        quiet = uf.score_horizon(rec('WAIT', atr=2.0), series((101, 99, 101)), 0, 1)
        big = uf.score_horizon(rec('WAIT', atr=2.0), series((105, 99, 103)), 0, 1)
        self.assertIsNone(quiet['dir_ok']); self.assertFalse(quiet['big_move'])
        self.assertTrue(big['big_move'])

    def test_nonsense_levels_are_dropped(self):
        self.assertEqual(uf.clean_levels('BUY', 100, 105, 103, None), (None, None, None))   # stop above price
        self.assertEqual(uf.clean_levels('SELL', 100, 95, 97, None), (None, None, None))    # stop below price
        self.assertEqual(uf.clean_levels('BUY', 100, 98, 103, 101), (98, 103, None))        # t2 below t1 dropped
        self.assertEqual(uf.clean_levels('WAIT', 100, 98, 103, 106), (None, None, None))
        self.assertEqual(uf.clean_levels('BUY', 100, None, 103, None), (None, None, None))


class Parsing(unittest.TestCase):
    def test_numbers(self):
        self.assertEqual(uf.parse_num('1.3337'), 1.3337)
        self.assertEqual(uf.parse_num('159.649 (limit)'), 159.649)
        self.assertEqual(uf.parse_num(2650), 2650.0)
        for bad in ('N/A', '', None, 'n/a'):
            self.assertIsNone(uf.parse_num(bad))
        self.assertEqual(uf.parse_score('6/10'), 6)
        self.assertIsNone(uf.parse_score('N/A'))

    def test_atr_needs_history(self):
        flat = [candle(f'2026-01-{i:02d}', 100, 102, 98, 100) for i in range(1, 20)]
        self.assertIsNone(uf.atr14(flat, 10))
        self.assertEqual(uf.atr14(flat, 15), 4.0)

    def test_record_needs_a_matching_candle(self):
        flat = [candle(f'2026-01-{i:02d}', 100, 102, 98, 100) for i in range(1, 20)]
        a = {'date': '2026-01-18', 'decision': 'buy', 'stop_loss': '95', 'target_1': '104', 'score': '7/10'}
        r = uf.make_record(a, flat)
        self.assertEqual((r['decision'], r['stop'], r['t1'], r['score']), ('BUY', 95.0, 104.0, 7))
        self.assertIsNone(uf.make_record({**a, 'date': '2027-01-01'}, flat))
        self.assertIsNone(uf.make_record({**a, 'decision': 'MAYBE'}, flat))

    def test_reference_is_the_price_the_ai_saw_not_the_final_close(self):
        flat = [candle(f'2026-01-{i:02d}', 100, 102, 98, 100) for i in range(1, 20)]
        a = {'date': '2026-01-18', 'decision': 'BUY', 'stop_loss': '95', 'target_1': '104'}
        seen = uf.seen_from_payload({'date': '2026-01-18', 'price': 99.5, 'atr': 3.3}, '2026-01-18')
        r = uf.make_record(a, flat, seen)
        self.assertEqual((r['price'], r['atr']), (99.5, 3.3))        # not the candle close (100) or computed ATR (4.0)
        self.assertIsNone(uf.seen_from_payload({'date': '2026-01-17', 'price': 99.5, 'atr': 3.3}, '2026-01-18'))  # wrong day
        self.assertIsNone(uf.seen_from_payload(None, '2026-01-18'))


class Merging(unittest.TestCase):
    def test_scored_record_is_never_replaced_but_unscored_is(self):
        scored = {'date': 'd1', 'decision': 'BUY', 'h1': {'x': 1}, 'h5': None}
        fresh = {'date': 'd1', 'decision': 'SELL', 'h1': None, 'h5': None}
        recs = [scored]; uf.upsert(recs, fresh); self.assertEqual(recs[0]['decision'], 'BUY')
        recs = [{'date': 'd1', 'decision': 'BUY', 'h1': None, 'h5': None}]; uf.upsert(recs, fresh)
        self.assertEqual(recs[0]['decision'], 'SELL')


if __name__ == '__main__':
    unittest.main()
