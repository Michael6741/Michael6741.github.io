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

- Windows on record: 1506 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 17:15–17:30 | $48,653.07 | $48,620.71 | -0.067% | DOWN |
| 12-30 17:00–17:15 | $48,642.17 | $48,653.07 | +0.022% | UP |
| 12-30 16:45–17:00 | $48,709.69 | $48,642.17 | -0.139% | DOWN |
| 12-30 16:30–16:45 | $48,800.90 | $48,709.69 | -0.187% | DOWN |
| 12-30 16:15–16:30 | $48,741.87 | $48,800.90 | +0.121% | UP |
| 12-30 16:00–16:15 | $48,841.70 | $48,741.87 | -0.204% | DOWN |
| 12-30 15:45–16:00 | $48,659.53 | $48,841.70 | +0.374% | UP |
| 12-30 15:30–15:45 | $48,860.62 | $48,659.53 | -0.412% | DOWN |

## ETH

- Windows on record: 1506 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.191%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 17:15–17:30 | $1,568.22 | $1,566.77 | -0.092% | DOWN |
| 12-30 17:00–17:15 | $1,569.77 | $1,568.22 | -0.099% | DOWN |
| 12-30 16:45–17:00 | $1,572.25 | $1,569.77 | -0.158% | DOWN |
| 12-30 16:30–16:45 | $1,575.20 | $1,572.25 | -0.187% | DOWN |
| 12-30 16:15–16:30 | $1,571.56 | $1,575.20 | +0.232% | UP |
| 12-30 16:00–16:15 | $1,576.17 | $1,571.56 | -0.292% | DOWN |
| 12-30 15:45–16:00 | $1,570.31 | $1,576.17 | +0.373% | UP |
| 12-30 15:30–15:45 | $1,581.69 | $1,570.31 | -0.720% | DOWN |

Updated 2026-12-30 17:33 UTC. Data: `data/kalshi/windows15.csv`.
