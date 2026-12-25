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

- Windows on record: 1011 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.275%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 13:30–13:45 | $49,552.40 | $49,575.25 | +0.046% | UP |
| 12-25 13:15–13:30 | $49,641.80 | $49,552.40 | -0.180% | DOWN |
| 12-25 13:00–13:15 | $50,245.02 | $49,641.80 | -1.201% | DOWN |
| 12-25 12:45–13:00 | $50,298.65 | $50,245.02 | -0.107% | DOWN |
| 12-25 12:30–12:45 | $50,347.20 | $50,298.65 | -0.096% | DOWN |
| 12-25 12:15–12:30 | $50,293.01 | $50,347.20 | +0.108% | UP |
| 12-25 12:00–12:15 | $50,317.22 | $50,293.01 | -0.048% | DOWN |
| 12-25 11:45–12:00 | $50,303.67 | $50,317.22 | +0.027% | UP |

## ETH

- Windows on record: 1011 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 13:30–13:45 | $1,584.86 | $1,583.09 | -0.112% | DOWN |
| 12-25 13:15–13:30 | $1,588.27 | $1,584.86 | -0.215% | DOWN |
| 12-25 13:00–13:15 | $1,607.96 | $1,588.27 | -1.224% | DOWN |
| 12-25 12:45–13:00 | $1,608.72 | $1,607.96 | -0.047% | DOWN |
| 12-25 12:30–12:45 | $1,612.04 | $1,608.72 | -0.206% | DOWN |
| 12-25 12:15–12:30 | $1,611.32 | $1,612.04 | +0.045% | UP |
| 12-25 12:00–12:15 | $1,608.99 | $1,611.32 | +0.145% | UP |
| 12-25 11:45–12:00 | $1,607.38 | $1,608.99 | +0.100% | UP |

Updated 2026-12-25 13:56 UTC. Data: `data/kalshi/windows15.csv`.
