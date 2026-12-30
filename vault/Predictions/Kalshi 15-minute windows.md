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

- Windows on record: 1462 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 06:15–06:30 | $48,656.60 | $48,707.05 | +0.104% | UP |
| 12-30 06:00–06:15 | $48,623.32 | $48,656.60 | +0.068% | UP |
| 12-30 05:45–06:00 | $48,604.97 | $48,623.32 | +0.038% | UP |
| 12-30 05:30–05:45 | $48,645.96 | $48,604.97 | -0.084% | DOWN |
| 12-30 05:15–05:30 | $48,349.49 | $48,645.96 | +0.613% | UP |
| 12-30 05:00–05:15 | $47,877.07 | $48,349.49 | +0.987% | UP |
| 12-30 04:45–05:00 | $47,925.72 | $47,877.07 | -0.102% | DOWN |
| 12-30 04:30–04:45 | $47,950.72 | $47,925.72 | -0.052% | DOWN |

## ETH

- Windows on record: 1462 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 06:15–06:30 | $1,575.08 | $1,577.91 | +0.180% | UP |
| 12-30 06:00–06:15 | $1,573.67 | $1,575.08 | +0.090% | UP |
| 12-30 05:45–06:00 | $1,571.41 | $1,573.67 | +0.144% | UP |
| 12-30 05:30–05:45 | $1,574.50 | $1,571.41 | -0.196% | DOWN |
| 12-30 05:15–05:30 | $1,557.53 | $1,574.50 | +1.089% | UP |
| 12-30 05:00–05:15 | $1,542.28 | $1,557.53 | +0.989% | UP |
| 12-30 04:45–05:00 | $1,542.24 | $1,542.28 | +0.003% | UP |
| 12-30 04:30–04:45 | $1,540.97 | $1,542.24 | +0.082% | UP |

Updated 2026-12-30 06:33 UTC. Data: `data/kalshi/windows15.csv`.
