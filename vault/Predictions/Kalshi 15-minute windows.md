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

- Windows on record: 1694 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.122%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 18:15–18:30 | $49,039.42 | $49,055.82 | +0.033% | UP |
| 01-01 18:00–18:15 | $49,137.53 | $49,039.42 | -0.200% | DOWN |
| 01-01 17:45–18:00 | $49,206.24 | $49,137.53 | -0.140% | DOWN |
| 01-01 17:30–17:45 | $49,216.77 | $49,206.24 | -0.021% | DOWN |
| 01-01 17:15–17:30 | $49,280.74 | $49,216.77 | -0.130% | DOWN |
| 01-01 17:00–17:15 | $49,065.89 | $49,280.74 | +0.438% | UP |
| 01-01 16:45–17:00 | $48,986.49 | $49,065.89 | +0.162% | UP |
| 01-01 16:30–16:45 | $49,118.83 | $48,986.49 | -0.269% | DOWN |

## ETH

- Windows on record: 1694 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.159%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 18:15–18:30 | $1,613.54 | $1,614.78 | +0.077% | UP |
| 01-01 18:00–18:15 | $1,618.38 | $1,613.54 | -0.299% | DOWN |
| 01-01 17:45–18:00 | $1,620.41 | $1,618.38 | -0.125% | DOWN |
| 01-01 17:30–17:45 | $1,622.15 | $1,620.41 | -0.107% | DOWN |
| 01-01 17:15–17:30 | $1,624.36 | $1,622.15 | -0.136% | DOWN |
| 01-01 17:00–17:15 | $1,613.66 | $1,624.36 | +0.663% | UP |
| 01-01 16:45–17:00 | $1,610.52 | $1,613.66 | +0.195% | UP |
| 01-01 16:30–16:45 | $1,617.32 | $1,610.52 | -0.420% | DOWN |

Updated 2027-01-01 18:33 UTC. Data: `data/kalshi/windows15.csv`.
