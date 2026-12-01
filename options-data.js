window.OPTIONS_DATA = {
  "generated": "2026-12-01T08:14:26Z",
  "source": "CBOE delayed quotes (previous session totals)",
  "rule": {
    "vol_oi_ratio": 3,
    "min_volume": 500
  },
  "tickers": {
    "SPY": {
      "ok": false,
      "slug": "spx",
      "error": "403 Client Error: Forbidden for url: https://cdn-api.cboe.com/api/global/delayed_quotes/options/SPY.json"
    },
    "USO": {
      "ok": false,
      "slug": "oil",
      "error": "403 Client Error: Forbidden for url: https://cdn-api.cboe.com/api/global/delayed_quotes/options/USO.json"
    },
    "SLV": {
      "ok": false,
      "slug": "xagusd",
      "error": "403 Client Error: Forbidden for url: https://cdn-api.cboe.com/api/global/delayed_quotes/options/SLV.json"
    }
  }
};
