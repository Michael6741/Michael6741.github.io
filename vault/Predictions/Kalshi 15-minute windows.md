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

- Windows on record: 170 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 74 up / 96 down (44% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 15:15–15:30 | $43,252.76 | $43,050.23 | -0.468% | DOWN |
| 12-16 15:00–15:15 | $43,402.50 | $43,252.76 | -0.345% | DOWN |
| 12-16 14:45–15:00 | $43,427.50 | $43,402.50 | -0.058% | DOWN |
| 12-16 14:30–14:45 | $43,359.28 | $43,427.50 | +0.157% | UP |
| 12-16 14:15–14:30 | $43,645.55 | $43,359.28 | -0.656% | DOWN |
| 12-16 14:00–14:15 | $43,743.13 | $43,645.55 | -0.223% | DOWN |
| 12-16 13:45–14:00 | $43,743.87 | $43,743.13 | -0.002% | DOWN |
| 12-16 13:30–13:45 | $43,871.39 | $43,743.87 | -0.291% | DOWN |

## ETH

- Windows on record: 170 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 81 up / 89 down (48% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 15:15–15:30 | $1,331.49 | $1,320.69 | -0.811% | DOWN |
| 12-16 15:00–15:15 | $1,337.42 | $1,331.49 | -0.443% | DOWN |
| 12-16 14:45–15:00 | $1,340.96 | $1,337.42 | -0.264% | DOWN |
| 12-16 14:30–14:45 | $1,338.50 | $1,340.96 | +0.184% | UP |
| 12-16 14:15–14:30 | $1,364.79 | $1,338.50 | -1.926% | DOWN |
| 12-16 14:00–14:15 | $1,368.44 | $1,364.79 | -0.267% | DOWN |
| 12-16 13:45–14:00 | $1,365.32 | $1,368.44 | +0.229% | UP |
| 12-16 13:30–13:45 | $1,371.62 | $1,365.32 | -0.459% | DOWN |

Updated 2026-12-16 15:33 UTC. Data: `data/kalshi/windows15.csv`.
