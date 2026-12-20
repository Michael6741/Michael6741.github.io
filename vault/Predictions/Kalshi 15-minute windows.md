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

- Windows on record: 490 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 234 up / 256 down (48% up)
- Typical move last 24h: ±0.147%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 01:15–01:30 | $46,978.52 | $46,914.56 | -0.136% | DOWN |
| 12-20 01:00–01:15 | $46,940.86 | $46,978.52 | +0.080% | UP |
| 12-20 00:45–01:00 | $46,967.00 | $46,940.86 | -0.056% | DOWN |
| 12-20 00:30–00:45 | $46,860.85 | $46,967.00 | +0.227% | UP |
| 12-20 00:15–00:30 | $46,883.32 | $46,860.85 | -0.048% | DOWN |
| 12-20 00:00–00:15 | $47,044.47 | $46,883.32 | -0.343% | DOWN |
| 12-19 23:45–00:00 | $47,093.43 | $47,044.47 | -0.104% | DOWN |
| 12-19 23:30–23:45 | $47,077.18 | $47,093.43 | +0.035% | UP |

## ETH

- Windows on record: 490 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 252 up / 238 down (51% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 01:15–01:30 | $1,564.32 | $1,562.00 | -0.148% | DOWN |
| 12-20 01:00–01:15 | $1,562.38 | $1,564.32 | +0.124% | UP |
| 12-20 00:45–01:00 | $1,564.07 | $1,562.38 | -0.108% | DOWN |
| 12-20 00:30–00:45 | $1,559.01 | $1,564.07 | +0.325% | UP |
| 12-20 00:15–00:30 | $1,558.53 | $1,559.01 | +0.031% | UP |
| 12-20 00:00–00:15 | $1,563.48 | $1,558.53 | -0.317% | DOWN |
| 12-19 23:45–00:00 | $1,564.42 | $1,563.48 | -0.060% | DOWN |
| 12-19 23:30–23:45 | $1,562.12 | $1,564.42 | +0.147% | UP |

Updated 2026-12-20 01:34 UTC. Data: `data/kalshi/windows15.csv`.
