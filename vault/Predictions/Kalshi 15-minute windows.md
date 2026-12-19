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

- Windows on record: 446 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 211 up / 235 down (47% up)
- Typical move last 24h: ±0.235%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 14:15–14:30 | $47,253.59 | $47,226.81 | -0.057% | DOWN |
| 12-19 14:00–14:15 | $47,264.61 | $47,253.59 | -0.023% | DOWN |
| 12-19 13:45–14:00 | $47,191.54 | $47,264.61 | +0.155% | UP |
| 12-19 13:30–13:45 | $47,259.50 | $47,191.54 | -0.144% | DOWN |
| 12-19 13:15–13:30 | $47,256.28 | $47,259.50 | +0.007% | UP |
| 12-19 13:00–13:15 | $47,157.70 | $47,256.28 | +0.209% | UP |
| 12-19 12:45–13:00 | $47,096.71 | $47,157.70 | +0.130% | UP |
| 12-19 12:30–12:45 | $47,077.67 | $47,096.71 | +0.040% | UP |

## ETH

- Windows on record: 446 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 227 up / 219 down (51% up)
- Typical move last 24h: ±0.288%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 14:15–14:30 | $1,562.26 | $1,561.47 | -0.051% | DOWN |
| 12-19 14:00–14:15 | $1,562.16 | $1,562.26 | +0.006% | UP |
| 12-19 13:45–14:00 | $1,558.22 | $1,562.16 | +0.253% | UP |
| 12-19 13:30–13:45 | $1,559.80 | $1,558.22 | -0.101% | DOWN |
| 12-19 13:15–13:30 | $1,562.99 | $1,559.80 | -0.204% | DOWN |
| 12-19 13:00–13:15 | $1,561.92 | $1,562.99 | +0.069% | UP |
| 12-19 12:45–13:00 | $1,558.42 | $1,561.92 | +0.225% | UP |
| 12-19 12:30–12:45 | $1,560.45 | $1,558.42 | -0.130% | DOWN |

Updated 2026-12-19 14:36 UTC. Data: `data/kalshi/windows15.csv`.
