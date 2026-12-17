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

- Windows on record: 246 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 116 up / 130 down (47% up)
- Typical move last 24h: ±0.241%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 12:15–12:30 | $45,672.18 | $45,757.97 | +0.188% | UP |
| 12-17 12:00–12:15 | $45,716.06 | $45,672.18 | -0.096% | DOWN |
| 12-17 11:45–12:00 | $45,643.46 | $45,716.06 | +0.159% | UP |
| 12-17 11:30–11:45 | $45,681.78 | $45,643.46 | -0.084% | DOWN |
| 12-17 11:15–11:30 | $45,722.50 | $45,681.78 | -0.089% | DOWN |
| 12-17 11:00–11:15 | $45,379.13 | $45,722.50 | +0.757% | UP |
| 12-17 10:45–11:00 | $45,423.10 | $45,379.13 | -0.097% | DOWN |
| 12-17 10:30–10:45 | $45,229.70 | $45,423.10 | +0.428% | UP |

## ETH

- Windows on record: 246 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 57 up (YES) / 39 down (NO)
- Last 7 days: 128 up / 118 down (52% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 12:15–12:30 | $1,435.11 | $1,440.91 | +0.404% | UP |
| 12-17 12:00–12:15 | $1,433.55 | $1,435.11 | +0.109% | UP |
| 12-17 11:45–12:00 | $1,429.61 | $1,433.55 | +0.276% | UP |
| 12-17 11:30–11:45 | $1,431.51 | $1,429.61 | -0.133% | DOWN |
| 12-17 11:15–11:30 | $1,435.60 | $1,431.51 | -0.285% | DOWN |
| 12-17 11:00–11:15 | $1,422.50 | $1,435.60 | +0.921% | UP |
| 12-17 10:45–11:00 | $1,420.44 | $1,422.50 | +0.145% | UP |
| 12-17 10:30–10:45 | $1,411.75 | $1,420.44 | +0.616% | UP |

Updated 2026-12-17 12:33 UTC. Data: `data/kalshi/windows15.csv`.
