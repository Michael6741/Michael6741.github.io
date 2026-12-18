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

- Windows on record: 355 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 163 up / 192 down (46% up)
- Typical move last 24h: ±0.247%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 15:30–15:45 | $45,089.43 | $44,878.93 | -0.467% | DOWN |
| 12-18 15:15–15:30 | $44,860.61 | $45,089.43 | +0.510% | UP |
| 12-18 15:00–15:15 | $44,677.54 | $44,860.61 | +0.410% | UP |
| 12-18 14:45–15:00 | $44,718.83 | $44,677.54 | -0.092% | DOWN |
| 12-18 14:30–14:45 | $44,190.92 | $44,718.83 | +1.195% | UP |
| 12-18 14:15–14:30 | $44,000.66 | $44,190.92 | +0.432% | UP |
| 12-18 14:00–14:15 | $44,053.23 | $44,000.66 | -0.119% | DOWN |
| 12-18 13:45–14:00 | $43,925.89 | $44,053.23 | +0.290% | UP |

## ETH

- Windows on record: 355 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 181 up / 174 down (51% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 15:30–15:45 | $1,474.19 | $1,472.94 | -0.085% | DOWN |
| 12-18 15:15–15:30 | $1,466.78 | $1,474.19 | +0.505% | UP |
| 12-18 15:00–15:15 | $1,459.22 | $1,466.78 | +0.518% | UP |
| 12-18 14:45–15:00 | $1,452.98 | $1,459.22 | +0.429% | UP |
| 12-18 14:30–14:45 | $1,438.03 | $1,452.98 | +1.040% | UP |
| 12-18 14:15–14:30 | $1,426.17 | $1,438.03 | +0.832% | UP |
| 12-18 14:00–14:15 | $1,425.65 | $1,426.17 | +0.036% | UP |
| 12-18 13:45–14:00 | $1,424.73 | $1,425.65 | +0.065% | UP |

Updated 2026-12-18 15:49 UTC. Data: `data/kalshi/windows15.csv`.
