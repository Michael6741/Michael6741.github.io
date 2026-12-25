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

- Windows on record: 998 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.254%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 10:15–10:30 | $50,385.14 | $50,473.55 | +0.175% | UP |
| 12-25 10:00–10:15 | $50,329.49 | $50,385.14 | +0.111% | UP |
| 12-25 09:45–10:00 | $50,241.56 | $50,329.49 | +0.175% | UP |
| 12-25 09:30–09:45 | $50,054.21 | $50,241.56 | +0.374% | UP |
| 12-25 09:15–09:30 | $49,963.12 | $50,054.21 | +0.182% | UP |
| 12-25 09:00–09:15 | $50,048.86 | $49,963.12 | -0.171% | DOWN |
| 12-25 08:45–09:00 | $49,860.58 | $50,048.86 | +0.378% | UP |
| 12-25 08:30–08:45 | $49,774.79 | $49,860.58 | +0.172% | UP |

## ETH

- Windows on record: 998 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.231%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 10:15–10:30 | $1,597.65 | $1,607.32 | +0.605% | UP |
| 12-25 10:00–10:15 | $1,596.03 | $1,597.65 | +0.102% | UP |
| 12-25 09:45–10:00 | $1,597.69 | $1,596.03 | -0.104% | DOWN |
| 12-25 09:30–09:45 | $1,595.73 | $1,597.69 | +0.123% | UP |
| 12-25 09:15–09:30 | $1,591.58 | $1,595.73 | +0.261% | UP |
| 12-25 09:00–09:15 | $1,593.09 | $1,591.58 | -0.095% | DOWN |
| 12-25 08:45–09:00 | $1,588.06 | $1,593.09 | +0.317% | UP |
| 12-25 08:30–08:45 | $1,580.53 | $1,588.06 | +0.476% | UP |

Updated 2026-12-25 10:34 UTC. Data: `data/kalshi/windows15.csv`.
