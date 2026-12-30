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

- Windows on record: 1490 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.164%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 13:15–13:30 | $48,574.40 | $48,536.95 | -0.077% | DOWN |
| 12-30 13:00–13:15 | $48,627.63 | $48,574.40 | -0.110% | DOWN |
| 12-30 12:45–13:00 | $48,670.74 | $48,627.63 | -0.089% | DOWN |
| 12-30 12:30–12:45 | $48,658.24 | $48,670.74 | +0.026% | UP |
| 12-30 12:15–12:30 | $48,674.98 | $48,658.24 | -0.034% | DOWN |
| 12-30 12:00–12:15 | $48,622.60 | $48,674.98 | +0.108% | UP |
| 12-30 11:45–12:00 | $48,816.62 | $48,622.60 | -0.397% | DOWN |
| 12-30 11:30–11:45 | $48,864.01 | $48,816.62 | -0.097% | DOWN |

## ETH

- Windows on record: 1490 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 13:15–13:30 | $1,575.07 | $1,572.70 | -0.150% | DOWN |
| 12-30 13:00–13:15 | $1,576.65 | $1,575.07 | -0.100% | DOWN |
| 12-30 12:45–13:00 | $1,577.85 | $1,576.65 | -0.076% | DOWN |
| 12-30 12:30–12:45 | $1,577.10 | $1,577.85 | +0.048% | UP |
| 12-30 12:15–12:30 | $1,574.97 | $1,577.10 | +0.135% | UP |
| 12-30 12:00–12:15 | $1,578.00 | $1,574.97 | -0.192% | DOWN |
| 12-30 11:45–12:00 | $1,583.69 | $1,578.00 | -0.359% | DOWN |
| 12-30 11:30–11:45 | $1,584.67 | $1,583.69 | -0.062% | DOWN |

Updated 2026-12-30 13:33 UTC. Data: `data/kalshi/windows15.csv`.
