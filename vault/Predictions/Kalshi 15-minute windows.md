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

- Windows on record: 942 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 20:15–20:30 | $48,232.48 | $48,341.68 | +0.226% | UP |
| 12-24 20:00–20:15 | $48,351.88 | $48,232.48 | -0.247% | DOWN |
| 12-24 19:45–20:00 | $48,337.48 | $48,351.88 | +0.030% | UP |
| 12-24 19:30–19:45 | $48,414.56 | $48,337.48 | -0.159% | DOWN |
| 12-24 19:15–19:30 | $48,400.39 | $48,414.56 | +0.029% | UP |
| 12-24 19:00–19:15 | $48,643.00 | $48,400.39 | -0.499% | DOWN |
| 12-24 18:45–19:00 | $48,618.31 | $48,643.00 | +0.051% | UP |
| 12-24 18:30–18:45 | $48,878.83 | $48,618.31 | -0.533% | DOWN |

## ETH

- Windows on record: 942 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.217%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 20:15–20:30 | $1,529.37 | $1,537.87 | +0.556% | UP |
| 12-24 20:00–20:15 | $1,533.11 | $1,529.37 | -0.244% | DOWN |
| 12-24 19:45–20:00 | $1,533.66 | $1,533.11 | -0.036% | DOWN |
| 12-24 19:30–19:45 | $1,537.04 | $1,533.66 | -0.220% | DOWN |
| 12-24 19:15–19:30 | $1,536.64 | $1,537.04 | +0.026% | UP |
| 12-24 19:00–19:15 | $1,544.94 | $1,536.64 | -0.537% | DOWN |
| 12-24 18:45–19:00 | $1,544.74 | $1,544.94 | +0.013% | UP |
| 12-24 18:30–18:45 | $1,555.53 | $1,544.74 | -0.694% | DOWN |

Updated 2026-12-24 20:33 UTC. Data: `data/kalshi/windows15.csv`.
