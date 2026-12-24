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

- Windows on record: 881 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 03:00–03:15 | $47,108.62 | $47,089.71 | -0.040% | DOWN |
| 12-24 02:45–03:00 | $47,125.63 | $47,108.62 | -0.036% | DOWN |
| 12-24 02:30–02:45 | $47,160.72 | $47,125.63 | -0.074% | DOWN |
| 12-24 02:15–02:30 | $47,193.33 | $47,160.72 | -0.069% | DOWN |
| 12-24 02:00–02:15 | $47,041.38 | $47,193.33 | +0.323% | UP |
| 12-24 01:45–02:00 | $47,080.84 | $47,041.38 | -0.084% | DOWN |
| 12-24 01:30–01:45 | $47,016.42 | $47,080.84 | +0.137% | UP |
| 12-24 01:15–01:30 | $47,119.99 | $47,016.42 | -0.220% | DOWN |

## ETH

- Windows on record: 881 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 03:00–03:15 | $1,532.42 | $1,529.96 | -0.161% | DOWN |
| 12-24 02:45–03:00 | $1,529.88 | $1,532.42 | +0.166% | UP |
| 12-24 02:30–02:45 | $1,531.71 | $1,529.88 | -0.119% | DOWN |
| 12-24 02:15–02:30 | $1,534.42 | $1,531.71 | -0.177% | DOWN |
| 12-24 02:00–02:15 | $1,529.18 | $1,534.42 | +0.343% | UP |
| 12-24 01:45–02:00 | $1,528.60 | $1,529.18 | +0.038% | UP |
| 12-24 01:30–01:45 | $1,525.75 | $1,528.60 | +0.187% | UP |
| 12-24 01:15–01:30 | $1,528.39 | $1,525.75 | -0.173% | DOWN |

Updated 2026-12-24 03:21 UTC. Data: `data/kalshi/windows15.csv`.
