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

- Windows on record: 1686 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.116%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 16:15–16:30 | $49,099.98 | $49,118.83 | +0.038% | UP |
| 01-01 16:00–16:15 | $49,049.55 | $49,099.98 | +0.103% | UP |
| 01-01 15:45–16:00 | $48,945.77 | $49,049.55 | +0.212% | UP |
| 01-01 15:30–15:45 | $48,895.68 | $48,945.77 | +0.102% | UP |
| 01-01 15:15–15:30 | $48,989.70 | $48,895.68 | -0.192% | DOWN |
| 01-01 15:00–15:15 | $48,889.39 | $48,989.70 | +0.205% | UP |
| 01-01 14:45–15:00 | $48,894.78 | $48,889.39 | -0.011% | DOWN |
| 01-01 14:30–14:45 | $49,144.18 | $48,894.78 | -0.507% | DOWN |

## ETH

- Windows on record: 1686 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.146%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 16:15–16:30 | $1,618.73 | $1,617.32 | -0.087% | DOWN |
| 01-01 16:00–16:15 | $1,614.83 | $1,618.73 | +0.241% | UP |
| 01-01 15:45–16:00 | $1,613.80 | $1,614.83 | +0.064% | UP |
| 01-01 15:30–15:45 | $1,611.82 | $1,613.80 | +0.123% | UP |
| 01-01 15:15–15:30 | $1,613.03 | $1,611.82 | -0.075% | DOWN |
| 01-01 15:00–15:15 | $1,605.38 | $1,613.03 | +0.476% | UP |
| 01-01 14:45–15:00 | $1,607.62 | $1,605.38 | -0.139% | DOWN |
| 01-01 14:30–14:45 | $1,612.10 | $1,607.62 | -0.278% | DOWN |

Updated 2027-01-01 16:33 UTC. Data: `data/kalshi/windows15.csv`.
