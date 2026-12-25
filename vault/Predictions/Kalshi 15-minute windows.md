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

- Windows on record: 966 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.233%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 02:15–02:30 | $49,450.34 | $49,470.60 | +0.041% | UP |
| 12-25 02:00–02:15 | $49,539.67 | $49,450.34 | -0.180% | DOWN |
| 12-25 01:45–02:00 | $49,418.26 | $49,539.67 | +0.246% | UP |
| 12-25 01:30–01:45 | $49,291.65 | $49,418.26 | +0.257% | UP |
| 12-25 01:15–01:30 | $49,466.70 | $49,291.65 | -0.354% | DOWN |
| 12-25 01:00–01:15 | $49,300.60 | $49,466.70 | +0.337% | UP |
| 12-25 00:45–01:00 | $49,268.99 | $49,300.60 | +0.064% | UP |
| 12-25 00:30–00:45 | $49,166.96 | $49,268.99 | +0.207% | UP |

## ETH

- Windows on record: 966 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.221%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 02:15–02:30 | $1,568.15 | $1,567.22 | -0.059% | DOWN |
| 12-25 02:00–02:15 | $1,569.13 | $1,568.15 | -0.062% | DOWN |
| 12-25 01:45–02:00 | $1,564.05 | $1,569.13 | +0.325% | UP |
| 12-25 01:30–01:45 | $1,561.16 | $1,564.05 | +0.185% | UP |
| 12-25 01:15–01:30 | $1,565.78 | $1,561.16 | -0.295% | DOWN |
| 12-25 01:00–01:15 | $1,559.69 | $1,565.78 | +0.391% | UP |
| 12-25 00:45–01:00 | $1,558.92 | $1,559.69 | +0.049% | UP |
| 12-25 00:30–00:45 | $1,557.16 | $1,558.92 | +0.113% | UP |

Updated 2026-12-25 02:36 UTC. Data: `data/kalshi/windows15.csv`.
