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

- Windows on record: 926 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 16:15–16:30 | $49,688.09 | $49,652.08 | -0.072% | DOWN |
| 12-24 16:00–16:15 | $49,375.05 | $49,688.09 | +0.634% | UP |
| 12-24 15:45–16:00 | $49,300.17 | $49,375.05 | +0.152% | UP |
| 12-24 15:30–15:45 | $49,499.76 | $49,300.17 | -0.403% | DOWN |
| 12-24 15:15–15:30 | $49,807.59 | $49,499.76 | -0.618% | DOWN |
| 12-24 15:00–15:15 | $49,010.62 | $49,807.59 | +1.626% | UP |
| 12-24 14:45–15:00 | $48,459.90 | $49,010.62 | +1.136% | UP |
| 12-24 14:30–14:45 | $48,329.31 | $48,459.90 | +0.270% | UP |

## ETH

- Windows on record: 926 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.205%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 16:15–16:30 | $1,582.36 | $1,579.31 | -0.193% | DOWN |
| 12-24 16:00–16:15 | $1,578.33 | $1,582.36 | +0.255% | UP |
| 12-24 15:45–16:00 | $1,577.74 | $1,578.33 | +0.037% | UP |
| 12-24 15:30–15:45 | $1,590.18 | $1,577.74 | -0.782% | DOWN |
| 12-24 15:15–15:30 | $1,598.73 | $1,590.18 | -0.535% | DOWN |
| 12-24 15:00–15:15 | $1,575.06 | $1,598.73 | +1.503% | UP |
| 12-24 14:45–15:00 | $1,563.18 | $1,575.06 | +0.760% | UP |
| 12-24 14:30–14:45 | $1,564.19 | $1,563.18 | -0.065% | DOWN |

Updated 2026-12-24 16:33 UTC. Data: `data/kalshi/windows15.csv`.
