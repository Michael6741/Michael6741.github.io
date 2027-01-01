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

- Windows on record: 1642 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 05:15–05:30 | $49,136.63 | $49,087.81 | -0.099% | DOWN |
| 01-01 05:00–05:15 | $49,082.83 | $49,136.63 | +0.110% | UP |
| 01-01 04:45–05:00 | $49,079.30 | $49,082.83 | +0.007% | UP |
| 01-01 04:30–04:45 | $49,170.23 | $49,079.30 | -0.185% | DOWN |
| 01-01 04:15–04:30 | $49,164.54 | $49,170.23 | +0.012% | UP |
| 01-01 04:00–04:15 | $49,159.04 | $49,164.54 | +0.011% | UP |
| 01-01 03:45–04:00 | $49,221.73 | $49,159.04 | -0.127% | DOWN |
| 01-01 03:30–03:45 | $49,263.40 | $49,221.73 | -0.085% | DOWN |

## ETH

- Windows on record: 1642 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.186%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 05:15–05:30 | $1,591.14 | $1,590.37 | -0.048% | DOWN |
| 01-01 05:00–05:15 | $1,587.54 | $1,591.14 | +0.227% | UP |
| 01-01 04:45–05:00 | $1,586.99 | $1,587.54 | +0.035% | UP |
| 01-01 04:30–04:45 | $1,590.36 | $1,586.99 | -0.212% | DOWN |
| 01-01 04:15–04:30 | $1,590.00 | $1,590.36 | +0.023% | UP |
| 01-01 04:00–04:15 | $1,590.96 | $1,590.00 | -0.060% | DOWN |
| 01-01 03:45–04:00 | $1,591.22 | $1,590.96 | -0.016% | DOWN |
| 01-01 03:30–03:45 | $1,592.89 | $1,591.22 | -0.105% | DOWN |

Updated 2027-01-01 05:33 UTC. Data: `data/kalshi/windows15.csv`.
