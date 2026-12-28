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

- Windows on record: 1306 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 15:15–15:30 | $48,566.01 | $48,710.47 | +0.297% | UP |
| 12-28 15:00–15:15 | $48,490.17 | $48,566.01 | +0.156% | UP |
| 12-28 14:45–15:00 | $48,481.94 | $48,490.17 | +0.017% | UP |
| 12-28 14:30–14:45 | $48,374.43 | $48,481.94 | +0.222% | UP |
| 12-28 14:15–14:30 | $48,558.83 | $48,374.43 | -0.380% | DOWN |
| 12-28 14:00–14:15 | $48,558.84 | $48,558.83 | -0.000% | DOWN |
| 12-28 13:45–14:00 | $48,832.95 | $48,558.84 | -0.561% | DOWN |
| 12-28 13:30–13:45 | $48,509.03 | $48,832.95 | +0.668% | UP |

## ETH

- Windows on record: 1306 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 15:15–15:30 | $1,539.93 | $1,543.84 | +0.254% | UP |
| 12-28 15:00–15:15 | $1,538.22 | $1,539.93 | +0.111% | UP |
| 12-28 14:45–15:00 | $1,537.35 | $1,538.22 | +0.057% | UP |
| 12-28 14:30–14:45 | $1,534.77 | $1,537.35 | +0.168% | UP |
| 12-28 14:15–14:30 | $1,541.84 | $1,534.77 | -0.459% | DOWN |
| 12-28 14:00–14:15 | $1,541.33 | $1,541.84 | +0.033% | UP |
| 12-28 13:45–14:00 | $1,547.87 | $1,541.33 | -0.422% | DOWN |
| 12-28 13:30–13:45 | $1,538.70 | $1,547.87 | +0.596% | UP |

Updated 2026-12-28 15:33 UTC. Data: `data/kalshi/windows15.csv`.
