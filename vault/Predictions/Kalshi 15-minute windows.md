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

- Windows on record: 990 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 08:15–08:30 | $49,718.71 | $49,774.79 | +0.113% | UP |
| 12-25 08:00–08:15 | $49,941.57 | $49,718.71 | -0.446% | DOWN |
| 12-25 07:45–08:00 | $49,502.58 | $49,941.57 | +0.887% | UP |
| 12-25 07:30–07:45 | $49,457.37 | $49,502.58 | +0.091% | UP |
| 12-25 07:15–07:30 | $49,754.55 | $49,457.37 | -0.597% | DOWN |
| 12-25 07:00–07:15 | $49,709.18 | $49,754.55 | +0.091% | UP |
| 12-25 06:45–07:00 | $49,664.46 | $49,709.18 | +0.090% | UP |
| 12-25 06:30–06:45 | $49,725.79 | $49,664.46 | -0.123% | DOWN |

## ETH

- Windows on record: 990 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.225%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 08:15–08:30 | $1,576.34 | $1,580.53 | +0.266% | UP |
| 12-25 08:00–08:15 | $1,579.38 | $1,576.34 | -0.193% | DOWN |
| 12-25 07:45–08:00 | $1,565.93 | $1,579.38 | +0.859% | UP |
| 12-25 07:30–07:45 | $1,566.78 | $1,565.93 | -0.054% | DOWN |
| 12-25 07:15–07:30 | $1,574.35 | $1,566.78 | -0.481% | DOWN |
| 12-25 07:00–07:15 | $1,572.23 | $1,574.35 | +0.135% | UP |
| 12-25 06:45–07:00 | $1,571.73 | $1,572.23 | +0.032% | UP |
| 12-25 06:30–06:45 | $1,573.46 | $1,571.73 | -0.110% | DOWN |

Updated 2026-12-25 08:34 UTC. Data: `data/kalshi/windows15.csv`.
