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

- Windows on record: 670 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 318 up / 352 down (47% up)
- Typical move last 24h: ±0.194%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 22:15–22:30 | $44,928.71 | $44,943.93 | +0.034% | UP |
| 12-21 22:00–22:15 | $44,868.46 | $44,928.71 | +0.134% | UP |
| 12-21 21:45–22:00 | $44,781.27 | $44,868.46 | +0.195% | UP |
| 12-21 21:30–21:45 | $44,785.85 | $44,781.27 | -0.010% | DOWN |
| 12-21 21:15–21:30 | $44,862.70 | $44,785.85 | -0.171% | DOWN |
| 12-21 21:00–21:15 | $44,652.95 | $44,862.70 | +0.470% | UP |
| 12-21 20:45–21:00 | $44,578.81 | $44,652.95 | +0.166% | UP |
| 12-21 20:30–20:45 | $44,557.46 | $44,578.81 | +0.048% | UP |

## ETH

- Windows on record: 670 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 324 down (52% up)
- Typical move last 24h: ±0.218%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 22:15–22:30 | $1,477.32 | $1,483.10 | +0.391% | UP |
| 12-21 22:00–22:15 | $1,475.95 | $1,477.32 | +0.093% | UP |
| 12-21 21:45–22:00 | $1,472.44 | $1,475.95 | +0.238% | UP |
| 12-21 21:30–21:45 | $1,472.66 | $1,472.44 | -0.015% | DOWN |
| 12-21 21:15–21:30 | $1,474.56 | $1,472.66 | -0.129% | DOWN |
| 12-21 21:00–21:15 | $1,469.51 | $1,474.56 | +0.344% | UP |
| 12-21 20:45–21:00 | $1,463.92 | $1,469.51 | +0.382% | UP |
| 12-21 20:30–20:45 | $1,463.32 | $1,463.92 | +0.041% | UP |

Updated 2026-12-21 22:33 UTC. Data: `data/kalshi/windows15.csv`.
