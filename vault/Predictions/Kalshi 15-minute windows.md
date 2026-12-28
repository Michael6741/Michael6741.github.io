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

- Windows on record: 1310 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 16:15–16:30 | $48,435.74 | $48,247.19 | -0.389% | DOWN |
| 12-28 16:00–16:15 | $48,497.00 | $48,435.74 | -0.126% | DOWN |
| 12-28 15:45–16:00 | $48,618.43 | $48,497.00 | -0.250% | DOWN |
| 12-28 15:30–15:45 | $48,710.47 | $48,618.43 | -0.189% | DOWN |
| 12-28 15:15–15:30 | $48,566.01 | $48,710.47 | +0.297% | UP |
| 12-28 15:00–15:15 | $48,490.17 | $48,566.01 | +0.156% | UP |
| 12-28 14:45–15:00 | $48,481.94 | $48,490.17 | +0.017% | UP |
| 12-28 14:30–14:45 | $48,374.43 | $48,481.94 | +0.222% | UP |

## ETH

- Windows on record: 1310 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 16:15–16:30 | $1,538.09 | $1,533.41 | -0.304% | DOWN |
| 12-28 16:00–16:15 | $1,539.24 | $1,538.09 | -0.075% | DOWN |
| 12-28 15:45–16:00 | $1,539.82 | $1,539.24 | -0.038% | DOWN |
| 12-28 15:30–15:45 | $1,543.84 | $1,539.82 | -0.260% | DOWN |
| 12-28 15:15–15:30 | $1,539.93 | $1,543.84 | +0.254% | UP |
| 12-28 15:00–15:15 | $1,538.22 | $1,539.93 | +0.111% | UP |
| 12-28 14:45–15:00 | $1,537.35 | $1,538.22 | +0.057% | UP |
| 12-28 14:30–14:45 | $1,534.77 | $1,537.35 | +0.168% | UP |

Updated 2026-12-28 16:33 UTC. Data: `data/kalshi/windows15.csv`.
