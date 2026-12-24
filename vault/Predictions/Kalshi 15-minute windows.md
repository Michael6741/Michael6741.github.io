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

- Windows on record: 874 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 01:15–01:30 | $47,119.99 | $47,016.42 | -0.220% | DOWN |
| 12-24 01:00–01:15 | $46,971.78 | $47,119.99 | +0.316% | UP |
| 12-24 00:45–01:00 | $47,026.52 | $46,971.78 | -0.116% | DOWN |
| 12-24 00:30–00:45 | $47,086.24 | $47,026.52 | -0.127% | DOWN |
| 12-24 00:15–00:30 | $46,954.03 | $47,086.24 | +0.282% | UP |
| 12-24 00:00–00:15 | $46,997.62 | $46,954.03 | -0.093% | DOWN |
| 12-23 23:45–00:00 | $46,984.76 | $46,997.62 | +0.027% | UP |
| 12-23 23:30–23:45 | $47,015.35 | $46,984.76 | -0.065% | DOWN |

## ETH

- Windows on record: 874 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 01:15–01:30 | $1,528.39 | $1,525.75 | -0.173% | DOWN |
| 12-24 01:00–01:15 | $1,523.97 | $1,528.39 | +0.290% | UP |
| 12-24 00:45–01:00 | $1,528.32 | $1,523.97 | -0.285% | DOWN |
| 12-24 00:30–00:45 | $1,531.43 | $1,528.32 | -0.203% | DOWN |
| 12-24 00:15–00:30 | $1,525.32 | $1,531.43 | +0.401% | UP |
| 12-24 00:00–00:15 | $1,524.15 | $1,525.32 | +0.077% | UP |
| 12-23 23:45–00:00 | $1,521.55 | $1,524.15 | +0.171% | UP |
| 12-23 23:30–23:45 | $1,522.38 | $1,521.55 | -0.054% | DOWN |

Updated 2026-12-24 01:34 UTC. Data: `data/kalshi/windows15.csv`.
