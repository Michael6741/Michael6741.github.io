---
tags: [kalshi, predictions, generated]
---
# Kalshi 15-minute windows

*Written by `bot/kalshi15.py` every hour; hand edits are lost.* Read only: no account, no bets.

Kalshi's 15-minute markets (KXBTC15M, KXETH15M) ask whether [[Bitcoin]] or Ether ends the window at or
above Kalshi's **target price**: the 60-second average of CF Benchmarks' real-time index just before
the window opens. The final price is the same average just before it closes.
Live view: the 15-minute panel on the home page (live Kalshi inside the desktop app).

## BTC

- Windows on record: 1646 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.175%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 06:15–06:30 | $49,130.77 | $49,267.29 | +0.278% | UP |
| 01-01 06:00–06:15 | $49,090.43 | $49,130.77 | +0.082% | UP |
| 01-01 05:45–06:00 | $49,076.39 | $49,090.43 | +0.029% | UP |
| 01-01 05:30–05:45 | $49,087.81 | $49,076.39 | -0.023% | DOWN |
| 01-01 05:15–05:30 | $49,136.63 | $49,087.81 | -0.099% | DOWN |
| 01-01 05:00–05:15 | $49,082.83 | $49,136.63 | +0.110% | UP |
| 01-01 04:45–05:00 | $49,079.30 | $49,082.83 | +0.007% | UP |
| 01-01 04:30–04:45 | $49,170.23 | $49,079.30 | -0.185% | DOWN |

## ETH

- Windows on record: 1646 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 06:15–06:30 | $1,593.57 | $1,598.88 | +0.333% | UP |
| 01-01 06:00–06:15 | $1,591.09 | $1,593.57 | +0.156% | UP |
| 01-01 05:45–06:00 | $1,591.51 | $1,591.09 | -0.026% | DOWN |
| 01-01 05:30–05:45 | $1,590.37 | $1,591.51 | +0.072% | UP |
| 01-01 05:15–05:30 | $1,591.14 | $1,590.37 | -0.048% | DOWN |
| 01-01 05:00–05:15 | $1,587.54 | $1,591.14 | +0.227% | UP |
| 01-01 04:45–05:00 | $1,586.99 | $1,587.54 | +0.035% | UP |
| 01-01 04:30–04:45 | $1,590.36 | $1,586.99 | -0.212% | DOWN |

Updated 2027-01-01 06:33 UTC. Data: `data/kalshi/windows15.csv`.
