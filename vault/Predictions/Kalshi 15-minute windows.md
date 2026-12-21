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

- Windows on record: 666 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 315 up / 351 down (47% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 21:15–21:30 | $44,862.70 | $44,785.85 | -0.171% | DOWN |
| 12-21 21:00–21:15 | $44,652.95 | $44,862.70 | +0.470% | UP |
| 12-21 20:45–21:00 | $44,578.81 | $44,652.95 | +0.166% | UP |
| 12-21 20:30–20:45 | $44,557.46 | $44,578.81 | +0.048% | UP |
| 12-21 20:15–20:30 | $44,755.79 | $44,557.46 | -0.443% | DOWN |
| 12-21 20:00–20:15 | $44,785.83 | $44,755.79 | -0.067% | DOWN |
| 12-21 19:45–20:00 | $44,786.19 | $44,785.83 | -0.001% | DOWN |
| 12-21 19:30–19:45 | $44,705.46 | $44,786.19 | +0.181% | UP |

## ETH

- Windows on record: 666 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 343 up / 323 down (52% up)
- Typical move last 24h: ±0.225%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 21:15–21:30 | $1,474.56 | $1,472.66 | -0.129% | DOWN |
| 12-21 21:00–21:15 | $1,469.51 | $1,474.56 | +0.344% | UP |
| 12-21 20:45–21:00 | $1,463.92 | $1,469.51 | +0.382% | UP |
| 12-21 20:30–20:45 | $1,463.32 | $1,463.92 | +0.041% | UP |
| 12-21 20:15–20:30 | $1,475.94 | $1,463.32 | -0.855% | DOWN |
| 12-21 20:00–20:15 | $1,477.45 | $1,475.94 | -0.102% | DOWN |
| 12-21 19:45–20:00 | $1,476.89 | $1,477.45 | +0.038% | UP |
| 12-21 19:30–19:45 | $1,474.59 | $1,476.89 | +0.156% | UP |

Updated 2026-12-21 21:34 UTC. Data: `data/kalshi/windows15.csv`.
