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

- Windows on record: 994 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.247%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 09:15–09:30 | $49,963.12 | $50,054.21 | +0.182% | UP |
| 12-25 09:00–09:15 | $50,048.86 | $49,963.12 | -0.171% | DOWN |
| 12-25 08:45–09:00 | $49,860.58 | $50,048.86 | +0.378% | UP |
| 12-25 08:30–08:45 | $49,774.79 | $49,860.58 | +0.172% | UP |
| 12-25 08:15–08:30 | $49,718.71 | $49,774.79 | +0.113% | UP |
| 12-25 08:00–08:15 | $49,941.57 | $49,718.71 | -0.446% | DOWN |
| 12-25 07:45–08:00 | $49,502.58 | $49,941.57 | +0.887% | UP |
| 12-25 07:30–07:45 | $49,457.37 | $49,502.58 | +0.091% | UP |

## ETH

- Windows on record: 994 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.226%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 09:15–09:30 | $1,591.58 | $1,595.73 | +0.261% | UP |
| 12-25 09:00–09:15 | $1,593.09 | $1,591.58 | -0.095% | DOWN |
| 12-25 08:45–09:00 | $1,588.06 | $1,593.09 | +0.317% | UP |
| 12-25 08:30–08:45 | $1,580.53 | $1,588.06 | +0.476% | UP |
| 12-25 08:15–08:30 | $1,576.34 | $1,580.53 | +0.266% | UP |
| 12-25 08:00–08:15 | $1,579.38 | $1,576.34 | -0.193% | DOWN |
| 12-25 07:45–08:00 | $1,565.93 | $1,579.38 | +0.859% | UP |
| 12-25 07:30–07:45 | $1,566.78 | $1,565.93 | -0.054% | DOWN |

Updated 2026-12-25 09:33 UTC. Data: `data/kalshi/windows15.csv`.
