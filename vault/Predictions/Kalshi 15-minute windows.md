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

- Windows on record: 554 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 267 up / 287 down (48% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 17:15–17:30 | $46,787.98 | $46,794.71 | +0.014% | UP |
| 12-20 17:00–17:15 | $46,709.97 | $46,787.98 | +0.167% | UP |
| 12-20 16:45–17:00 | $46,528.19 | $46,709.97 | +0.391% | UP |
| 12-20 16:30–16:45 | $46,485.14 | $46,528.19 | +0.093% | UP |
| 12-20 16:15–16:30 | $46,493.53 | $46,485.14 | -0.018% | DOWN |
| 12-20 16:00–16:15 | $46,345.80 | $46,493.53 | +0.319% | UP |
| 12-20 15:45–16:00 | $46,309.97 | $46,345.80 | +0.077% | UP |
| 12-20 15:30–15:45 | $46,314.12 | $46,309.97 | -0.009% | DOWN |

## ETH

- Windows on record: 554 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 288 up / 266 down (52% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 17:15–17:30 | $1,546.06 | $1,549.34 | +0.212% | UP |
| 12-20 17:00–17:15 | $1,542.49 | $1,546.06 | +0.231% | UP |
| 12-20 16:45–17:00 | $1,539.35 | $1,542.49 | +0.204% | UP |
| 12-20 16:30–16:45 | $1,538.49 | $1,539.35 | +0.056% | UP |
| 12-20 16:15–16:30 | $1,536.49 | $1,538.49 | +0.130% | UP |
| 12-20 16:00–16:15 | $1,532.46 | $1,536.49 | +0.263% | UP |
| 12-20 15:45–16:00 | $1,529.75 | $1,532.46 | +0.177% | UP |
| 12-20 15:30–15:45 | $1,529.29 | $1,529.75 | +0.030% | UP |

Updated 2026-12-20 17:33 UTC. Data: `data/kalshi/windows15.csv`.
