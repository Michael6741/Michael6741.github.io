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

- Windows on record: 858 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.235%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 21:15–21:30 | $46,862.80 | $46,878.50 | +0.034% | UP |
| 12-23 21:00–21:15 | $47,147.66 | $46,862.80 | -0.604% | DOWN |
| 12-23 20:45–21:00 | $47,247.67 | $47,147.66 | -0.212% | DOWN |
| 12-23 20:30–20:45 | $47,132.87 | $47,247.67 | +0.244% | UP |
| 12-23 20:15–20:30 | $47,043.24 | $47,132.87 | +0.191% | UP |
| 12-23 20:00–20:15 | $47,022.03 | $47,043.24 | +0.045% | UP |
| 12-23 19:45–20:00 | $47,039.20 | $47,022.03 | -0.036% | DOWN |
| 12-23 19:30–19:45 | $47,024.71 | $47,039.20 | +0.031% | UP |

## ETH

- Windows on record: 858 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.238%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 21:15–21:30 | $1,513.08 | $1,515.04 | +0.130% | UP |
| 12-23 21:00–21:15 | $1,521.53 | $1,513.08 | -0.555% | DOWN |
| 12-23 20:45–21:00 | $1,521.78 | $1,521.53 | -0.016% | DOWN |
| 12-23 20:30–20:45 | $1,516.50 | $1,521.78 | +0.348% | UP |
| 12-23 20:15–20:30 | $1,515.06 | $1,516.50 | +0.095% | UP |
| 12-23 20:00–20:15 | $1,513.05 | $1,515.06 | +0.133% | UP |
| 12-23 19:45–20:00 | $1,513.60 | $1,513.05 | -0.036% | DOWN |
| 12-23 19:30–19:45 | $1,512.64 | $1,513.60 | +0.064% | UP |

Updated 2026-12-23 21:34 UTC. Data: `data/kalshi/windows15.csv`.
