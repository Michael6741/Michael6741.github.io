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

- Windows on record: 1014 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 14:15–14:30 | $49,815.18 | $49,606.52 | -0.419% | DOWN |
| 12-25 14:00–14:15 | $49,704.94 | $49,815.18 | +0.222% | UP |
| 12-25 13:45–14:00 | $49,575.25 | $49,704.94 | +0.262% | UP |
| 12-25 13:30–13:45 | $49,552.40 | $49,575.25 | +0.046% | UP |
| 12-25 13:15–13:30 | $49,641.80 | $49,552.40 | -0.180% | DOWN |
| 12-25 13:00–13:15 | $50,245.02 | $49,641.80 | -1.201% | DOWN |
| 12-25 12:45–13:00 | $50,298.65 | $50,245.02 | -0.107% | DOWN |
| 12-25 12:30–12:45 | $50,347.20 | $50,298.65 | -0.096% | DOWN |

## ETH

- Windows on record: 1014 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 14:15–14:30 | $1,591.76 | $1,585.99 | -0.362% | DOWN |
| 12-25 14:00–14:15 | $1,587.52 | $1,591.76 | +0.267% | UP |
| 12-25 13:45–14:00 | $1,583.09 | $1,587.52 | +0.280% | UP |
| 12-25 13:30–13:45 | $1,584.86 | $1,583.09 | -0.112% | DOWN |
| 12-25 13:15–13:30 | $1,588.27 | $1,584.86 | -0.215% | DOWN |
| 12-25 13:00–13:15 | $1,607.96 | $1,588.27 | -1.224% | DOWN |
| 12-25 12:45–13:00 | $1,608.72 | $1,607.96 | -0.047% | DOWN |
| 12-25 12:30–12:45 | $1,612.04 | $1,608.72 | -0.206% | DOWN |

Updated 2026-12-25 14:35 UTC. Data: `data/kalshi/windows15.csv`.
