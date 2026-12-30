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

- Windows on record: 1522 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 21:15–21:30 | $48,364.18 | $48,658.57 | +0.609% | UP |
| 12-30 21:00–21:15 | $48,234.45 | $48,364.18 | +0.269% | UP |
| 12-30 20:45–21:00 | $48,278.60 | $48,234.45 | -0.091% | DOWN |
| 12-30 20:30–20:45 | $48,337.31 | $48,278.60 | -0.121% | DOWN |
| 12-30 20:15–20:30 | $48,374.46 | $48,337.31 | -0.077% | DOWN |
| 12-30 20:00–20:15 | $48,351.10 | $48,374.46 | +0.048% | UP |
| 12-30 19:45–20:00 | $48,306.55 | $48,351.10 | +0.092% | UP |
| 12-30 19:30–19:45 | $48,243.62 | $48,306.55 | +0.130% | UP |

## ETH

- Windows on record: 1522 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.205%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 21:15–21:30 | $1,558.66 | $1,562.66 | +0.257% | UP |
| 12-30 21:00–21:15 | $1,556.99 | $1,558.66 | +0.107% | UP |
| 12-30 20:45–21:00 | $1,560.60 | $1,556.99 | -0.231% | DOWN |
| 12-30 20:30–20:45 | $1,562.84 | $1,560.60 | -0.143% | DOWN |
| 12-30 20:15–20:30 | $1,561.40 | $1,562.84 | +0.092% | UP |
| 12-30 20:00–20:15 | $1,559.27 | $1,561.40 | +0.137% | UP |
| 12-30 19:45–20:00 | $1,557.39 | $1,559.27 | +0.121% | UP |
| 12-30 19:30–19:45 | $1,554.31 | $1,557.39 | +0.198% | UP |

Updated 2026-12-30 21:34 UTC. Data: `data/kalshi/windows15.csv`.
