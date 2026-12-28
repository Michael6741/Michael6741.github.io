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

- Windows on record: 1314 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.208%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 17:15–17:30 | $48,566.30 | $48,577.93 | +0.024% | UP |
| 12-28 17:00–17:15 | $48,558.08 | $48,566.30 | +0.017% | UP |
| 12-28 16:45–17:00 | $48,371.62 | $48,558.08 | +0.386% | UP |
| 12-28 16:30–16:45 | $48,247.19 | $48,371.62 | +0.258% | UP |
| 12-28 16:15–16:30 | $48,435.74 | $48,247.19 | -0.389% | DOWN |
| 12-28 16:00–16:15 | $48,497.00 | $48,435.74 | -0.126% | DOWN |
| 12-28 15:45–16:00 | $48,618.43 | $48,497.00 | -0.250% | DOWN |
| 12-28 15:30–15:45 | $48,710.47 | $48,618.43 | -0.189% | DOWN |

## ETH

- Windows on record: 1314 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 17:15–17:30 | $1,544.83 | $1,544.67 | -0.010% | DOWN |
| 12-28 17:00–17:15 | $1,544.48 | $1,544.83 | +0.023% | UP |
| 12-28 16:45–17:00 | $1,539.40 | $1,544.48 | +0.330% | UP |
| 12-28 16:30–16:45 | $1,533.41 | $1,539.40 | +0.391% | UP |
| 12-28 16:15–16:30 | $1,538.09 | $1,533.41 | -0.304% | DOWN |
| 12-28 16:00–16:15 | $1,539.24 | $1,538.09 | -0.075% | DOWN |
| 12-28 15:45–16:00 | $1,539.82 | $1,539.24 | -0.038% | DOWN |
| 12-28 15:30–15:45 | $1,543.84 | $1,539.82 | -0.260% | DOWN |

Updated 2026-12-28 17:33 UTC. Data: `data/kalshi/windows15.csv`.
