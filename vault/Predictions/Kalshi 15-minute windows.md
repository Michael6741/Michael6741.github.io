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

- Windows on record: 1502 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.170%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 16:15–16:30 | $48,741.87 | $48,800.90 | +0.121% | UP |
| 12-30 16:00–16:15 | $48,841.70 | $48,741.87 | -0.204% | DOWN |
| 12-30 15:45–16:00 | $48,659.53 | $48,841.70 | +0.374% | UP |
| 12-30 15:30–15:45 | $48,860.62 | $48,659.53 | -0.412% | DOWN |
| 12-30 15:15–15:30 | $48,903.34 | $48,860.62 | -0.087% | DOWN |
| 12-30 15:00–15:15 | $49,072.88 | $48,903.34 | -0.345% | DOWN |
| 12-30 14:45–15:00 | $48,896.90 | $49,072.88 | +0.360% | UP |
| 12-30 14:30–14:45 | $48,923.20 | $48,896.90 | -0.054% | DOWN |

## ETH

- Windows on record: 1502 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.190%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 16:15–16:30 | $1,571.56 | $1,575.20 | +0.232% | UP |
| 12-30 16:00–16:15 | $1,576.17 | $1,571.56 | -0.292% | DOWN |
| 12-30 15:45–16:00 | $1,570.31 | $1,576.17 | +0.373% | UP |
| 12-30 15:30–15:45 | $1,581.69 | $1,570.31 | -0.720% | DOWN |
| 12-30 15:15–15:30 | $1,582.23 | $1,581.69 | -0.034% | DOWN |
| 12-30 15:00–15:15 | $1,584.90 | $1,582.23 | -0.169% | DOWN |
| 12-30 14:45–15:00 | $1,583.52 | $1,584.90 | +0.087% | UP |
| 12-30 14:30–14:45 | $1,587.55 | $1,583.52 | -0.254% | DOWN |

Updated 2026-12-30 16:33 UTC. Data: `data/kalshi/windows15.csv`.
