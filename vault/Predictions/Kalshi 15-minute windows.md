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

- Windows on record: 1718 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 00:15–00:30 | $46,807.23 | $46,649.97 | -0.336% | DOWN |
| 01-02 00:00–00:15 | $47,351.76 | $46,807.23 | -1.150% | DOWN |
| 01-01 23:45–00:00 | $47,261.51 | $47,351.76 | +0.191% | UP |
| 01-01 23:30–23:45 | $47,077.54 | $47,261.51 | +0.391% | UP |
| 01-01 23:15–23:30 | $47,260.68 | $47,077.54 | -0.388% | DOWN |
| 01-01 23:00–23:15 | $47,490.50 | $47,260.68 | -0.484% | DOWN |
| 01-01 22:45–23:00 | $47,425.56 | $47,490.50 | +0.137% | UP |
| 01-01 22:30–22:45 | $47,825.74 | $47,425.56 | -0.837% | DOWN |

## ETH

- Windows on record: 1718 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.194%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 00:15–00:30 | $1,532.59 | $1,531.96 | -0.041% | DOWN |
| 01-02 00:00–00:15 | $1,549.14 | $1,532.59 | -1.068% | DOWN |
| 01-01 23:45–00:00 | $1,547.44 | $1,549.14 | +0.110% | UP |
| 01-01 23:30–23:45 | $1,543.87 | $1,547.44 | +0.231% | UP |
| 01-01 23:15–23:30 | $1,550.77 | $1,543.87 | -0.445% | DOWN |
| 01-01 23:00–23:15 | $1,560.46 | $1,550.77 | -0.621% | DOWN |
| 01-01 22:45–23:00 | $1,560.20 | $1,560.46 | +0.017% | UP |
| 01-01 22:30–22:45 | $1,572.42 | $1,560.20 | -0.777% | DOWN |

Updated 2027-01-02 00:33 UTC. Data: `data/kalshi/windows15.csv`.
