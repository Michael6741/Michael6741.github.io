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

- Windows on record: 1170 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.109%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 05:15–05:30 | $49,166.77 | $49,194.56 | +0.057% | UP |
| 12-27 05:00–05:15 | $49,161.88 | $49,166.77 | +0.010% | UP |
| 12-27 04:45–05:00 | $49,206.06 | $49,161.88 | -0.090% | DOWN |
| 12-27 04:30–04:45 | $49,234.22 | $49,206.06 | -0.057% | DOWN |
| 12-27 04:15–04:30 | $49,320.68 | $49,234.22 | -0.175% | DOWN |
| 12-27 04:00–04:15 | $49,253.18 | $49,320.68 | +0.137% | UP |
| 12-27 03:45–04:00 | $49,270.86 | $49,253.18 | -0.036% | DOWN |
| 12-27 03:30–03:45 | $49,215.70 | $49,270.86 | +0.112% | UP |

## ETH

- Windows on record: 1170 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.114%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 05:15–05:30 | $1,576.02 | $1,577.03 | +0.064% | UP |
| 12-27 05:00–05:15 | $1,576.63 | $1,576.02 | -0.039% | DOWN |
| 12-27 04:45–05:00 | $1,577.64 | $1,576.63 | -0.064% | DOWN |
| 12-27 04:30–04:45 | $1,576.71 | $1,577.64 | +0.059% | UP |
| 12-27 04:15–04:30 | $1,579.94 | $1,576.71 | -0.204% | DOWN |
| 12-27 04:00–04:15 | $1,578.34 | $1,579.94 | +0.101% | UP |
| 12-27 03:45–04:00 | $1,578.33 | $1,578.34 | +0.001% | UP |
| 12-27 03:30–03:45 | $1,576.53 | $1,578.33 | +0.114% | UP |

Updated 2026-12-27 05:34 UTC. Data: `data/kalshi/windows15.csv`.
