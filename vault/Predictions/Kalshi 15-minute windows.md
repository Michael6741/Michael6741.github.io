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

- Windows on record: 1342 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 00:15–00:30 | $48,954.41 | $48,932.98 | -0.044% | DOWN |
| 12-29 00:00–00:15 | $48,965.89 | $48,954.41 | -0.023% | DOWN |
| 12-28 23:45–00:00 | $48,993.39 | $48,965.89 | -0.056% | DOWN |
| 12-28 23:30–23:45 | $48,796.73 | $48,993.39 | +0.403% | UP |
| 12-28 23:15–23:30 | $48,672.99 | $48,796.73 | +0.254% | UP |
| 12-28 23:00–23:15 | $48,673.83 | $48,672.99 | -0.002% | DOWN |
| 12-28 22:45–23:00 | $48,642.45 | $48,673.83 | +0.065% | UP |
| 12-28 22:30–22:45 | $48,559.43 | $48,642.45 | +0.171% | UP |

## ETH

- Windows on record: 1342 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 00:15–00:30 | $1,573.50 | $1,571.77 | -0.110% | DOWN |
| 12-29 00:00–00:15 | $1,573.39 | $1,573.50 | +0.007% | UP |
| 12-28 23:45–00:00 | $1,572.97 | $1,573.39 | +0.027% | UP |
| 12-28 23:30–23:45 | $1,563.86 | $1,572.97 | +0.583% | UP |
| 12-28 23:15–23:30 | $1,559.86 | $1,563.86 | +0.256% | UP |
| 12-28 23:00–23:15 | $1,559.02 | $1,559.86 | +0.054% | UP |
| 12-28 22:45–23:00 | $1,557.26 | $1,559.02 | +0.113% | UP |
| 12-28 22:30–22:45 | $1,554.89 | $1,557.26 | +0.152% | UP |

Updated 2026-12-29 00:33 UTC. Data: `data/kalshi/windows15.csv`.
