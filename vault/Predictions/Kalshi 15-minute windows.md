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

- Windows on record: 1598 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.275%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 18:15–18:30 | $49,076.08 | $49,048.94 | -0.055% | DOWN |
| 12-31 18:00–18:15 | $49,049.81 | $49,076.08 | +0.054% | UP |
| 12-31 17:45–18:00 | $49,169.65 | $49,049.81 | -0.244% | DOWN |
| 12-31 17:30–17:45 | $49,171.98 | $49,169.65 | -0.005% | DOWN |
| 12-31 17:15–17:30 | $49,060.29 | $49,171.98 | +0.228% | UP |
| 12-31 17:00–17:15 | $49,068.55 | $49,060.29 | -0.017% | DOWN |
| 12-31 16:45–17:00 | $49,148.25 | $49,068.55 | -0.162% | DOWN |
| 12-31 16:30–16:45 | $49,189.89 | $49,148.25 | -0.085% | DOWN |

## ETH

- Windows on record: 1598 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.266%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 18:15–18:30 | $1,581.44 | $1,579.27 | -0.137% | DOWN |
| 12-31 18:00–18:15 | $1,579.97 | $1,581.44 | +0.093% | UP |
| 12-31 17:45–18:00 | $1,582.73 | $1,579.97 | -0.174% | DOWN |
| 12-31 17:30–17:45 | $1,583.29 | $1,582.73 | -0.035% | DOWN |
| 12-31 17:15–17:30 | $1,582.22 | $1,583.29 | +0.068% | UP |
| 12-31 17:00–17:15 | $1,585.42 | $1,582.22 | -0.202% | DOWN |
| 12-31 16:45–17:00 | $1,585.61 | $1,585.42 | -0.012% | DOWN |
| 12-31 16:30–16:45 | $1,585.64 | $1,585.61 | -0.002% | DOWN |

Updated 2026-12-31 18:33 UTC. Data: `data/kalshi/windows15.csv`.
