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

- Windows on record: 870 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 00:15–00:30 | $46,954.03 | $47,086.24 | +0.282% | UP |
| 12-24 00:00–00:15 | $46,997.62 | $46,954.03 | -0.093% | DOWN |
| 12-23 23:45–00:00 | $46,984.76 | $46,997.62 | +0.027% | UP |
| 12-23 23:30–23:45 | $47,015.35 | $46,984.76 | -0.065% | DOWN |
| 12-23 23:15–23:30 | $47,035.01 | $47,015.35 | -0.042% | DOWN |
| 12-23 23:00–23:15 | $46,993.83 | $47,035.01 | +0.088% | UP |
| 12-23 22:45–23:00 | $47,036.78 | $46,993.83 | -0.091% | DOWN |
| 12-23 22:30–22:45 | $47,157.91 | $47,036.78 | -0.257% | DOWN |

## ETH

- Windows on record: 870 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 356 up / 316 down (53% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 00:15–00:30 | $1,525.32 | $1,531.43 | +0.401% | UP |
| 12-24 00:00–00:15 | $1,524.15 | $1,525.32 | +0.077% | UP |
| 12-23 23:45–00:00 | $1,521.55 | $1,524.15 | +0.171% | UP |
| 12-23 23:30–23:45 | $1,522.38 | $1,521.55 | -0.054% | DOWN |
| 12-23 23:15–23:30 | $1,522.17 | $1,522.38 | +0.014% | UP |
| 12-23 23:00–23:15 | $1,517.16 | $1,522.17 | +0.330% | UP |
| 12-23 22:45–23:00 | $1,520.26 | $1,517.16 | -0.204% | DOWN |
| 12-23 22:30–22:45 | $1,526.80 | $1,520.26 | -0.428% | DOWN |

Updated 2026-12-24 00:34 UTC. Data: `data/kalshi/windows15.csv`.
