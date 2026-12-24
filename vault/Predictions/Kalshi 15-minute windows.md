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

- Windows on record: 922 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 15:15–15:30 | $49,807.59 | $49,499.76 | -0.618% | DOWN |
| 12-24 15:00–15:15 | $49,010.62 | $49,807.59 | +1.626% | UP |
| 12-24 14:45–15:00 | $48,459.90 | $49,010.62 | +1.136% | UP |
| 12-24 14:30–14:45 | $48,329.31 | $48,459.90 | +0.270% | UP |
| 12-24 14:15–14:30 | $48,514.02 | $48,329.31 | -0.381% | DOWN |
| 12-24 14:00–14:15 | $48,544.45 | $48,514.02 | -0.063% | DOWN |
| 12-24 13:45–14:00 | $48,631.91 | $48,544.45 | -0.180% | DOWN |
| 12-24 13:30–13:45 | $48,590.74 | $48,631.91 | +0.085% | UP |

## ETH

- Windows on record: 922 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 15:15–15:30 | $1,598.73 | $1,590.18 | -0.535% | DOWN |
| 12-24 15:00–15:15 | $1,575.06 | $1,598.73 | +1.503% | UP |
| 12-24 14:45–15:00 | $1,563.18 | $1,575.06 | +0.760% | UP |
| 12-24 14:30–14:45 | $1,564.19 | $1,563.18 | -0.065% | DOWN |
| 12-24 14:15–14:30 | $1,569.73 | $1,564.19 | -0.353% | DOWN |
| 12-24 14:00–14:15 | $1,566.84 | $1,569.73 | +0.184% | UP |
| 12-24 13:45–14:00 | $1,570.30 | $1,566.84 | -0.220% | DOWN |
| 12-24 13:30–13:45 | $1,568.13 | $1,570.30 | +0.138% | UP |

Updated 2026-12-24 15:34 UTC. Data: `data/kalshi/windows15.csv`.
