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

- Windows on record: 822 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 12:15–12:30 | $47,282.06 | $47,336.13 | +0.114% | UP |
| 12-23 12:00–12:15 | $47,184.49 | $47,282.06 | +0.207% | UP |
| 12-23 11:45–12:00 | $47,143.61 | $47,184.49 | +0.087% | UP |
| 12-23 11:30–11:45 | $47,120.92 | $47,143.61 | +0.048% | UP |
| 12-23 11:15–11:30 | $47,159.89 | $47,120.92 | -0.083% | DOWN |
| 12-23 11:00–11:15 | $47,151.41 | $47,159.89 | +0.018% | UP |
| 12-23 10:45–11:00 | $47,230.22 | $47,151.41 | -0.167% | DOWN |
| 12-23 10:30–10:45 | $47,203.56 | $47,230.22 | +0.057% | UP |

## ETH

- Windows on record: 822 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 12:15–12:30 | $1,521.83 | $1,525.12 | +0.216% | UP |
| 12-23 12:00–12:15 | $1,518.52 | $1,521.83 | +0.218% | UP |
| 12-23 11:45–12:00 | $1,516.33 | $1,518.52 | +0.144% | UP |
| 12-23 11:30–11:45 | $1,514.19 | $1,516.33 | +0.141% | UP |
| 12-23 11:15–11:30 | $1,516.92 | $1,514.19 | -0.180% | DOWN |
| 12-23 11:00–11:15 | $1,515.05 | $1,516.92 | +0.123% | UP |
| 12-23 10:45–11:00 | $1,516.93 | $1,515.05 | -0.124% | DOWN |
| 12-23 10:30–10:45 | $1,517.23 | $1,516.93 | -0.020% | DOWN |

Updated 2026-12-23 12:33 UTC. Data: `data/kalshi/windows15.csv`.
