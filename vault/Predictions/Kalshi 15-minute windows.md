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

- Windows on record: 1494 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 14:15–14:30 | $48,778.39 | $48,923.20 | +0.297% | UP |
| 12-30 14:00–14:15 | $48,726.80 | $48,778.39 | +0.106% | UP |
| 12-30 13:45–14:00 | $48,630.08 | $48,726.80 | +0.199% | UP |
| 12-30 13:30–13:45 | $48,536.95 | $48,630.08 | +0.192% | UP |
| 12-30 13:15–13:30 | $48,574.40 | $48,536.95 | -0.077% | DOWN |
| 12-30 13:00–13:15 | $48,627.63 | $48,574.40 | -0.110% | DOWN |
| 12-30 12:45–13:00 | $48,670.74 | $48,627.63 | -0.089% | DOWN |
| 12-30 12:30–12:45 | $48,658.24 | $48,670.74 | +0.026% | UP |

## ETH

- Windows on record: 1494 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.187%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 14:15–14:30 | $1,580.14 | $1,587.55 | +0.469% | UP |
| 12-30 14:00–14:15 | $1,578.70 | $1,580.14 | +0.091% | UP |
| 12-30 13:45–14:00 | $1,575.51 | $1,578.70 | +0.203% | UP |
| 12-30 13:30–13:45 | $1,572.70 | $1,575.51 | +0.179% | UP |
| 12-30 13:15–13:30 | $1,575.07 | $1,572.70 | -0.150% | DOWN |
| 12-30 13:00–13:15 | $1,576.65 | $1,575.07 | -0.100% | DOWN |
| 12-30 12:45–13:00 | $1,577.85 | $1,576.65 | -0.076% | DOWN |
| 12-30 12:30–12:45 | $1,577.10 | $1,577.85 | +0.048% | UP |

Updated 2026-12-30 14:35 UTC. Data: `data/kalshi/windows15.csv`.
