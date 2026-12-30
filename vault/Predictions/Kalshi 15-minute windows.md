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

- Windows on record: 1458 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.176%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 05:15–05:30 | $48,349.49 | $48,645.96 | +0.613% | UP |
| 12-30 05:00–05:15 | $47,877.07 | $48,349.49 | +0.987% | UP |
| 12-30 04:45–05:00 | $47,925.72 | $47,877.07 | -0.102% | DOWN |
| 12-30 04:30–04:45 | $47,950.72 | $47,925.72 | -0.052% | DOWN |
| 12-30 04:15–04:30 | $47,809.78 | $47,950.72 | +0.295% | UP |
| 12-30 04:00–04:15 | $47,865.17 | $47,809.78 | -0.116% | DOWN |
| 12-30 03:45–04:00 | $48,084.98 | $47,865.17 | -0.457% | DOWN |
| 12-30 03:30–03:45 | $48,179.34 | $48,084.98 | -0.196% | DOWN |

## ETH

- Windows on record: 1458 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 05:15–05:30 | $1,557.53 | $1,574.50 | +1.089% | UP |
| 12-30 05:00–05:15 | $1,542.28 | $1,557.53 | +0.989% | UP |
| 12-30 04:45–05:00 | $1,542.24 | $1,542.28 | +0.003% | UP |
| 12-30 04:30–04:45 | $1,540.97 | $1,542.24 | +0.082% | UP |
| 12-30 04:15–04:30 | $1,537.37 | $1,540.97 | +0.234% | UP |
| 12-30 04:00–04:15 | $1,538.03 | $1,537.37 | -0.043% | DOWN |
| 12-30 03:45–04:00 | $1,542.86 | $1,538.03 | -0.313% | DOWN |
| 12-30 03:30–03:45 | $1,544.51 | $1,542.86 | -0.107% | DOWN |

Updated 2026-12-30 05:33 UTC. Data: `data/kalshi/windows15.csv`.
