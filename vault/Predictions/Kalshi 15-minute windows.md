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

- Windows on record: 1714 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.157%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 23:15–23:30 | $47,260.68 | $47,077.54 | -0.388% | DOWN |
| 01-01 23:00–23:15 | $47,490.50 | $47,260.68 | -0.484% | DOWN |
| 01-01 22:45–23:00 | $47,425.56 | $47,490.50 | +0.137% | UP |
| 01-01 22:30–22:45 | $47,825.74 | $47,425.56 | -0.837% | DOWN |
| 01-01 22:15–22:30 | $47,691.80 | $47,825.74 | +0.281% | UP |
| 01-01 22:00–22:15 | $47,798.42 | $47,691.80 | -0.223% | DOWN |
| 01-01 21:45–22:00 | $47,622.29 | $47,798.42 | +0.370% | UP |
| 01-01 21:30–21:45 | $47,850.39 | $47,622.29 | -0.477% | DOWN |

## ETH

- Windows on record: 1714 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 23:15–23:30 | $1,550.77 | $1,543.87 | -0.445% | DOWN |
| 01-01 23:00–23:15 | $1,560.46 | $1,550.77 | -0.621% | DOWN |
| 01-01 22:45–23:00 | $1,560.20 | $1,560.46 | +0.017% | UP |
| 01-01 22:30–22:45 | $1,572.42 | $1,560.20 | -0.777% | DOWN |
| 01-01 22:15–22:30 | $1,567.56 | $1,572.42 | +0.310% | UP |
| 01-01 22:00–22:15 | $1,570.13 | $1,567.56 | -0.164% | DOWN |
| 01-01 21:45–22:00 | $1,565.77 | $1,570.13 | +0.279% | UP |
| 01-01 21:30–21:45 | $1,568.54 | $1,565.77 | -0.177% | DOWN |

Updated 2027-01-01 23:34 UTC. Data: `data/kalshi/windows15.csv`.
