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

- Windows on record: 1682 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 15:15–15:30 | $48,989.70 | $48,895.68 | -0.192% | DOWN |
| 01-01 15:00–15:15 | $48,889.39 | $48,989.70 | +0.205% | UP |
| 01-01 14:45–15:00 | $48,894.78 | $48,889.39 | -0.011% | DOWN |
| 01-01 14:30–14:45 | $49,144.18 | $48,894.78 | -0.507% | DOWN |
| 01-01 14:15–14:30 | $49,349.91 | $49,144.18 | -0.417% | DOWN |
| 01-01 14:00–14:15 | $49,469.63 | $49,349.91 | -0.242% | DOWN |
| 01-01 13:45–14:00 | $49,497.33 | $49,469.63 | -0.056% | DOWN |
| 01-01 13:30–13:45 | $49,442.68 | $49,497.33 | +0.111% | UP |

## ETH

- Windows on record: 1682 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 15:15–15:30 | $1,613.03 | $1,611.82 | -0.075% | DOWN |
| 01-01 15:00–15:15 | $1,605.38 | $1,613.03 | +0.476% | UP |
| 01-01 14:45–15:00 | $1,607.62 | $1,605.38 | -0.139% | DOWN |
| 01-01 14:30–14:45 | $1,612.10 | $1,607.62 | -0.278% | DOWN |
| 01-01 14:15–14:30 | $1,616.38 | $1,612.10 | -0.265% | DOWN |
| 01-01 14:00–14:15 | $1,620.06 | $1,616.38 | -0.227% | DOWN |
| 01-01 13:45–14:00 | $1,622.74 | $1,620.06 | -0.165% | DOWN |
| 01-01 13:30–13:45 | $1,622.10 | $1,622.74 | +0.040% | UP |

Updated 2027-01-01 15:33 UTC. Data: `data/kalshi/windows15.csv`.
