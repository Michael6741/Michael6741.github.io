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

- Windows on record: 1174 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.107%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 06:15–06:30 | $49,214.79 | $49,217.82 | +0.006% | UP |
| 12-27 06:00–06:15 | $49,209.19 | $49,214.79 | +0.011% | UP |
| 12-27 05:45–06:00 | $49,222.02 | $49,209.19 | -0.026% | DOWN |
| 12-27 05:30–05:45 | $49,194.56 | $49,222.02 | +0.056% | UP |
| 12-27 05:15–05:30 | $49,166.77 | $49,194.56 | +0.057% | UP |
| 12-27 05:00–05:15 | $49,161.88 | $49,166.77 | +0.010% | UP |
| 12-27 04:45–05:00 | $49,206.06 | $49,161.88 | -0.090% | DOWN |
| 12-27 04:30–04:45 | $49,234.22 | $49,206.06 | -0.057% | DOWN |

## ETH

- Windows on record: 1174 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.114%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 06:15–06:30 | $1,576.29 | $1,576.77 | +0.030% | UP |
| 12-27 06:00–06:15 | $1,577.23 | $1,576.29 | -0.060% | DOWN |
| 12-27 05:45–06:00 | $1,577.93 | $1,577.23 | -0.044% | DOWN |
| 12-27 05:30–05:45 | $1,577.03 | $1,577.93 | +0.057% | UP |
| 12-27 05:15–05:30 | $1,576.02 | $1,577.03 | +0.064% | UP |
| 12-27 05:00–05:15 | $1,576.63 | $1,576.02 | -0.039% | DOWN |
| 12-27 04:45–05:00 | $1,577.64 | $1,576.63 | -0.064% | DOWN |
| 12-27 04:30–04:45 | $1,576.71 | $1,577.64 | +0.059% | UP |

Updated 2026-12-27 06:34 UTC. Data: `data/kalshi/windows15.csv`.
