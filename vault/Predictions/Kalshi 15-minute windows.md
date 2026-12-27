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

- Windows on record: 1166 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.114%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 04:15–04:30 | $49,320.68 | $49,234.22 | -0.175% | DOWN |
| 12-27 04:00–04:15 | $49,253.18 | $49,320.68 | +0.137% | UP |
| 12-27 03:45–04:00 | $49,270.86 | $49,253.18 | -0.036% | DOWN |
| 12-27 03:30–03:45 | $49,215.70 | $49,270.86 | +0.112% | UP |
| 12-27 03:15–03:30 | $49,220.08 | $49,215.70 | -0.009% | DOWN |
| 12-27 03:00–03:15 | $49,176.51 | $49,220.08 | +0.089% | UP |
| 12-27 02:45–03:00 | $49,190.31 | $49,176.51 | -0.028% | DOWN |
| 12-27 02:30–02:45 | $49,157.39 | $49,190.31 | +0.067% | UP |

## ETH

- Windows on record: 1166 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.118%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 04:15–04:30 | $1,579.94 | $1,576.71 | -0.204% | DOWN |
| 12-27 04:00–04:15 | $1,578.34 | $1,579.94 | +0.101% | UP |
| 12-27 03:45–04:00 | $1,578.33 | $1,578.34 | +0.001% | UP |
| 12-27 03:30–03:45 | $1,576.53 | $1,578.33 | +0.114% | UP |
| 12-27 03:15–03:30 | $1,576.53 | $1,576.53 | +0.000% | UP |
| 12-27 03:00–03:15 | $1,575.16 | $1,576.53 | +0.087% | UP |
| 12-27 02:45–03:00 | $1,576.66 | $1,575.16 | -0.095% | DOWN |
| 12-27 02:30–02:45 | $1,575.65 | $1,576.66 | +0.064% | UP |

Updated 2026-12-27 04:34 UTC. Data: `data/kalshi/windows15.csv`.
