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

- Windows on record: 854 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 20:15–20:30 | $47,043.24 | $47,132.87 | +0.191% | UP |
| 12-23 20:00–20:15 | $47,022.03 | $47,043.24 | +0.045% | UP |
| 12-23 19:45–20:00 | $47,039.20 | $47,022.03 | -0.036% | DOWN |
| 12-23 19:30–19:45 | $47,024.71 | $47,039.20 | +0.031% | UP |
| 12-23 19:15–19:30 | $46,961.54 | $47,024.71 | +0.135% | UP |
| 12-23 19:00–19:15 | $46,869.41 | $46,961.54 | +0.197% | UP |
| 12-23 18:45–19:00 | $46,900.16 | $46,869.41 | -0.066% | DOWN |
| 12-23 18:30–18:45 | $46,901.38 | $46,900.16 | -0.003% | DOWN |

## ETH

- Windows on record: 854 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.249%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 20:15–20:30 | $1,515.06 | $1,516.50 | +0.095% | UP |
| 12-23 20:00–20:15 | $1,513.05 | $1,515.06 | +0.133% | UP |
| 12-23 19:45–20:00 | $1,513.60 | $1,513.05 | -0.036% | DOWN |
| 12-23 19:30–19:45 | $1,512.64 | $1,513.60 | +0.064% | UP |
| 12-23 19:15–19:30 | $1,513.58 | $1,512.64 | -0.062% | DOWN |
| 12-23 19:00–19:15 | $1,510.31 | $1,513.58 | +0.216% | UP |
| 12-23 18:45–19:00 | $1,510.61 | $1,510.31 | -0.020% | DOWN |
| 12-23 18:30–18:45 | $1,510.22 | $1,510.61 | +0.026% | UP |

Updated 2026-12-23 20:33 UTC. Data: `data/kalshi/windows15.csv`.
