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

- Windows on record: 946 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 21:15–21:30 | $48,517.39 | $48,481.87 | -0.073% | DOWN |
| 12-24 21:00–21:15 | $48,551.76 | $48,517.39 | -0.071% | DOWN |
| 12-24 20:45–21:00 | $48,400.29 | $48,551.76 | +0.313% | UP |
| 12-24 20:30–20:45 | $48,341.68 | $48,400.29 | +0.121% | UP |
| 12-24 20:15–20:30 | $48,232.48 | $48,341.68 | +0.226% | UP |
| 12-24 20:00–20:15 | $48,351.88 | $48,232.48 | -0.247% | DOWN |
| 12-24 19:45–20:00 | $48,337.48 | $48,351.88 | +0.030% | UP |
| 12-24 19:30–19:45 | $48,414.56 | $48,337.48 | -0.159% | DOWN |

## ETH

- Windows on record: 946 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.219%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 21:15–21:30 | $1,546.47 | $1,546.16 | -0.020% | DOWN |
| 12-24 21:00–21:15 | $1,544.79 | $1,546.47 | +0.109% | UP |
| 12-24 20:45–21:00 | $1,542.01 | $1,544.79 | +0.180% | UP |
| 12-24 20:30–20:45 | $1,537.87 | $1,542.01 | +0.269% | UP |
| 12-24 20:15–20:30 | $1,529.37 | $1,537.87 | +0.556% | UP |
| 12-24 20:00–20:15 | $1,533.11 | $1,529.37 | -0.244% | DOWN |
| 12-24 19:45–20:00 | $1,533.66 | $1,533.11 | -0.036% | DOWN |
| 12-24 19:30–19:45 | $1,537.04 | $1,533.66 | -0.220% | DOWN |

Updated 2026-12-24 21:33 UTC. Data: `data/kalshi/windows15.csv`.
