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

- Windows on record: 166 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 73 up / 93 down (44% up)
- Typical move last 24h: ±0.288%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 14:15–14:30 | $43,645.55 | $43,359.28 | -0.656% | DOWN |
| 12-16 14:00–14:15 | $43,743.13 | $43,645.55 | -0.223% | DOWN |
| 12-16 13:45–14:00 | $43,743.87 | $43,743.13 | -0.002% | DOWN |
| 12-16 13:30–13:45 | $43,871.39 | $43,743.87 | -0.291% | DOWN |
| 12-16 13:15–13:30 | $43,876.76 | $43,871.39 | -0.012% | DOWN |
| 12-16 13:00–13:15 | $44,073.82 | $43,876.76 | -0.447% | DOWN |
| 12-16 12:45–13:00 | $44,186.26 | $44,073.82 | -0.255% | DOWN |
| 12-16 12:30–12:45 | $44,181.76 | $44,186.26 | +0.010% | UP |

## ETH

- Windows on record: 166 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 80 up / 86 down (48% up)
- Typical move last 24h: ±0.293%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 14:15–14:30 | $1,364.79 | $1,338.50 | -1.926% | DOWN |
| 12-16 14:00–14:15 | $1,368.44 | $1,364.79 | -0.267% | DOWN |
| 12-16 13:45–14:00 | $1,365.32 | $1,368.44 | +0.229% | UP |
| 12-16 13:30–13:45 | $1,371.62 | $1,365.32 | -0.459% | DOWN |
| 12-16 13:15–13:30 | $1,370.94 | $1,371.62 | +0.050% | UP |
| 12-16 13:00–13:15 | $1,375.55 | $1,370.94 | -0.335% | DOWN |
| 12-16 12:45–13:00 | $1,373.99 | $1,375.55 | +0.114% | UP |
| 12-16 12:30–12:45 | $1,373.61 | $1,373.99 | +0.028% | UP |

Updated 2026-12-16 14:35 UTC. Data: `data/kalshi/windows15.csv`.
