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

- Windows on record: 818 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.290%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 11:15–11:30 | $47,159.89 | $47,120.92 | -0.083% | DOWN |
| 12-23 11:00–11:15 | $47,151.41 | $47,159.89 | +0.018% | UP |
| 12-23 10:45–11:00 | $47,230.22 | $47,151.41 | -0.167% | DOWN |
| 12-23 10:30–10:45 | $47,203.56 | $47,230.22 | +0.057% | UP |
| 12-23 10:15–10:30 | $47,296.97 | $47,203.56 | -0.198% | DOWN |
| 12-23 10:00–10:15 | $47,110.60 | $47,296.97 | +0.396% | UP |
| 12-23 09:45–10:00 | $47,142.25 | $47,110.60 | -0.067% | DOWN |
| 12-23 09:30–09:45 | $47,107.81 | $47,142.25 | +0.073% | UP |

## ETH

- Windows on record: 818 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 11:15–11:30 | $1,516.92 | $1,514.19 | -0.180% | DOWN |
| 12-23 11:00–11:15 | $1,515.05 | $1,516.92 | +0.123% | UP |
| 12-23 10:45–11:00 | $1,516.93 | $1,515.05 | -0.124% | DOWN |
| 12-23 10:30–10:45 | $1,517.23 | $1,516.93 | -0.020% | DOWN |
| 12-23 10:15–10:30 | $1,519.72 | $1,517.23 | -0.164% | DOWN |
| 12-23 10:00–10:15 | $1,518.63 | $1,519.72 | +0.072% | UP |
| 12-23 09:45–10:00 | $1,518.63 | $1,518.63 | +0.000% | UP |
| 12-23 09:30–09:45 | $1,518.07 | $1,518.63 | +0.037% | UP |

Updated 2026-12-23 11:34 UTC. Data: `data/kalshi/windows15.csv`.
