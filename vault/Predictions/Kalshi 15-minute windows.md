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

- Windows on record: 826 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 13:15–13:30 | $47,225.50 | $47,247.93 | +0.048% | UP |
| 12-23 13:00–13:15 | $47,192.49 | $47,225.50 | +0.070% | UP |
| 12-23 12:45–13:00 | $47,324.02 | $47,192.49 | -0.278% | DOWN |
| 12-23 12:30–12:45 | $47,336.13 | $47,324.02 | -0.026% | DOWN |
| 12-23 12:15–12:30 | $47,282.06 | $47,336.13 | +0.114% | UP |
| 12-23 12:00–12:15 | $47,184.49 | $47,282.06 | +0.207% | UP |
| 12-23 11:45–12:00 | $47,143.61 | $47,184.49 | +0.087% | UP |
| 12-23 11:30–11:45 | $47,120.92 | $47,143.61 | +0.048% | UP |

## ETH

- Windows on record: 826 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.275%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 13:15–13:30 | $1,520.02 | $1,517.93 | -0.138% | DOWN |
| 12-23 13:00–13:15 | $1,520.83 | $1,520.02 | -0.053% | DOWN |
| 12-23 12:45–13:00 | $1,523.37 | $1,520.83 | -0.167% | DOWN |
| 12-23 12:30–12:45 | $1,525.12 | $1,523.37 | -0.115% | DOWN |
| 12-23 12:15–12:30 | $1,521.83 | $1,525.12 | +0.216% | UP |
| 12-23 12:00–12:15 | $1,518.52 | $1,521.83 | +0.218% | UP |
| 12-23 11:45–12:00 | $1,516.33 | $1,518.52 | +0.144% | UP |
| 12-23 11:30–11:45 | $1,514.19 | $1,516.33 | +0.141% | UP |

Updated 2026-12-23 13:34 UTC. Data: `data/kalshi/windows15.csv`.
