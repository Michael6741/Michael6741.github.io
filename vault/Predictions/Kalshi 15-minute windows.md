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

- Windows on record: 1518 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 20:15–20:30 | $48,374.46 | $48,337.31 | -0.077% | DOWN |
| 12-30 20:00–20:15 | $48,351.10 | $48,374.46 | +0.048% | UP |
| 12-30 19:45–20:00 | $48,306.55 | $48,351.10 | +0.092% | UP |
| 12-30 19:30–19:45 | $48,243.62 | $48,306.55 | +0.130% | UP |
| 12-30 19:15–19:30 | $48,279.10 | $48,243.62 | -0.073% | DOWN |
| 12-30 19:00–19:15 | $48,270.57 | $48,279.10 | +0.018% | UP |
| 12-30 18:45–19:00 | $48,415.31 | $48,270.57 | -0.299% | DOWN |
| 12-30 18:30–18:45 | $48,391.82 | $48,415.31 | +0.049% | UP |

## ETH

- Windows on record: 1518 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 20:15–20:30 | $1,561.40 | $1,562.84 | +0.092% | UP |
| 12-30 20:00–20:15 | $1,559.27 | $1,561.40 | +0.137% | UP |
| 12-30 19:45–20:00 | $1,557.39 | $1,559.27 | +0.121% | UP |
| 12-30 19:30–19:45 | $1,554.31 | $1,557.39 | +0.198% | UP |
| 12-30 19:15–19:30 | $1,557.85 | $1,554.31 | -0.227% | DOWN |
| 12-30 19:00–19:15 | $1,557.24 | $1,557.85 | +0.039% | UP |
| 12-30 18:45–19:00 | $1,562.93 | $1,557.24 | -0.364% | DOWN |
| 12-30 18:30–18:45 | $1,560.63 | $1,562.93 | +0.147% | UP |

Updated 2026-12-30 20:34 UTC. Data: `data/kalshi/windows15.csv`.
