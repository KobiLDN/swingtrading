"""Hand-worked tests for update_options.py (#16). Run: python -m unittest Trading/test_options.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import update_options as u

TODAY = '2026-11-30'


def opt(sym, vol, oi, last=None, bid=None, ask=None, iv=0.2):
    return {'option': sym, 'volume': vol, 'open_interest': oi, 'last_trade_price': last,
            'bid': bid, 'ask': ask, 'iv': iv}


def payload(*options):
    return {'timestamp': '2026-11-27 16:15:00', 'data': {'current_price': 728.32, 'options': list(options)}}


class ParseOcc(unittest.TestCase):
    def test_call(self):
        self.assertEqual(u.parse_occ('SPY261218C00600000'),
                         {'expiry': '2026-12-18', 'type': 'call', 'strike': 600.0})

    def test_put_fractional_strike(self):
        self.assertEqual(u.parse_occ('SLV270115P00027500'),
                         {'expiry': '2027-01-15', 'type': 'put', 'strike': 27.5})

    def test_bad_symbols(self):
        self.assertIsNone(u.parse_occ('garbage'))
        self.assertIsNone(u.parse_occ('SPY261318C00600000'))   # month 13
        self.assertIsNone(u.parse_occ(None))


class Scan(unittest.TestCase):
    def test_flags_volume_over_3x_open_interest(self):
        # 2,000 traded vs 500 open (4x); 2,000 x $6 x 100 = $1.2M >= $1M
        s, f = u.scan(payload(opt('SPY261218C00750000', 2000, 500, last=6.0)), 1_000_000, TODAY)
        self.assertEqual(len(f), 1)
        self.assertEqual(f[0]['premium'], 1_200_000)
        self.assertEqual(f[0]['ratio'], 4.0)
        self.assertEqual(s['flagged_call_premium'], 1_200_000)
        self.assertEqual(s['flagged_put_premium'], 0)

    def test_exactly_3x_is_not_flagged(self):
        s, f = u.scan(payload(opt('SPY261218C00750000', 1500, 500, last=10.0)), 1_000_000, TODAY)
        self.assertEqual(f, [])

    def test_zero_open_interest_is_new_and_flagged(self):
        s, f = u.scan(payload(opt('SPY261218P00700000', 1000, 0, last=12.0)), 1_000_000, TODAY)
        self.assertEqual(len(f), 1)
        self.assertIsNone(f[0]['ratio'])
        self.assertEqual(f[0]['type'], 'put')

    def test_premium_below_minimum(self):
        # 5,000 x $1.99 x 100 = $995,000 < $1M
        s, f = u.scan(payload(opt('SPY261218C00800000', 5000, 100, last=1.99)), 1_000_000, TODAY)
        self.assertEqual(f, [])

    def test_volume_below_minimum(self):
        s, f = u.scan(payload(opt('USO261218C00080000', 499, 0, last=50.0)), 100_000, TODAY)
        self.assertEqual(f, [])

    def test_expired_contract_skipped(self):
        s, f = u.scan(payload(opt('SPY261127C00700000', 9000, 10, last=5.0)), 1_000_000, TODAY)
        self.assertEqual(f, [])

    def test_within_7_days_skipped(self):
        # TODAY = 2026-11-30; Dec 7 is exactly 7 days away → skip (#30)
        s, f = u.scan(payload(opt('SPY261207C00700000', 2000, 100, last=10.0)), 1_000_000, TODAY)
        self.assertEqual(f, [])

    def test_8_days_out_kept(self):
        # Dec 8 is 8 days away → keep
        s, f = u.scan(payload(opt('SPY261208C00700000', 2000, 100, last=10.0)), 1_000_000, TODAY)
        self.assertEqual(len(f), 1)

    def test_uses_mid_when_no_last_trade(self):
        # mid (2.0 + 2.4) / 2 = 2.2; 1,000 x 2.2 x 100 = $220,000
        s, f = u.scan(payload(opt('USO261218C00080000', 1000, 100, last=0, bid=2.0, ask=2.4)), 100_000, TODAY)
        self.assertEqual(f[0]['price'], 2.2)
        self.assertEqual(f[0]['premium'], 220_000)

    def test_no_price_skipped_and_bad_symbol_skipped(self):
        s, f = u.scan(payload(opt('USO261218C00080000', 1000, 0), opt('nonsense', 9000, 0, last=9)), 100_000, TODAY)
        self.assertEqual(f, [])
        self.assertEqual(s['contracts'], 2)

    def test_sorted_by_premium_and_capped(self):
        opts = [opt('SPY261218C%08d' % (700000 + i * 1000), 1000 + i * 100, 0, last=20.0) for i in range(15)]
        s, f = u.scan(payload(*opts), 1_000_000, TODAY)
        self.assertEqual(s['flagged_count'], 15)
        self.assertEqual(len(f), u.TOP_N)
        self.assertEqual(f[0]['volume'], 2400)
        self.assertTrue(all(f[i]['premium'] >= f[i + 1]['premium'] for i in range(len(f) - 1)))

    def test_summary_fields_and_empty_payload(self):
        s, f = u.scan(payload(), 1_000_000, TODAY)
        self.assertEqual(s['price'], 728.32)
        self.assertEqual(s['as_of'], '2026-11-27 16:15:00')
        s, f = u.scan({}, 1_000_000, TODAY)
        self.assertEqual((s['contracts'], f), (0, []))


if __name__ == '__main__':
    unittest.main()
