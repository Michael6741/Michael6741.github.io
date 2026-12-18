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

- Windows on record: 358 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 165 up / 193 down (46% up)
- Typical move last 24h: ±0.270%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 16:15–16:30 | $45,094.80 | $45,649.94 | +1.231% | UP |
| 12-18 16:00–16:15 | $45,262.76 | $45,094.80 | -0.371% | DOWN |
| 12-18 15:45–16:00 | $44,878.93 | $45,262.76 | +0.855% | UP |
| 12-18 15:30–15:45 | $45,089.43 | $44,878.93 | -0.467% | DOWN |
| 12-18 15:15–15:30 | $44,860.61 | $45,089.43 | +0.510% | UP |
| 12-18 15:00–15:15 | $44,677.54 | $44,860.61 | +0.410% | UP |
| 12-18 14:45–15:00 | $44,718.83 | $44,677.54 | -0.092% | DOWN |
| 12-18 14:30–14:45 | $44,190.92 | $44,718.83 | +1.195% | UP |

## ETH

- Windows on record: 358 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 183 up / 175 down (51% up)
- Typical move last 24h: ±0.275%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 16:15–16:30 | $1,486.46 | $1,499.62 | +0.885% | UP |
| 12-18 16:00–16:15 | $1,494.55 | $1,486.46 | -0.541% | DOWN |
| 12-18 15:45–16:00 | $1,472.94 | $1,494.55 | +1.467% | UP |
| 12-18 15:30–15:45 | $1,474.19 | $1,472.94 | -0.085% | DOWN |
| 12-18 15:15–15:30 | $1,466.78 | $1,474.19 | +0.505% | UP |
| 12-18 15:00–15:15 | $1,459.22 | $1,466.78 | +0.518% | UP |
| 12-18 14:45–15:00 | $1,452.98 | $1,459.22 | +0.429% | UP |
| 12-18 14:30–14:45 | $1,438.03 | $1,452.98 | +1.040% | UP |

Updated 2026-12-18 16:34 UTC. Data: `data/kalshi/windows15.csv`.
