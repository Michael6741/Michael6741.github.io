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

- Windows on record: 962 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.230%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 01:15–01:30 | $49,466.70 | $49,291.65 | -0.354% | DOWN |
| 12-25 01:00–01:15 | $49,300.60 | $49,466.70 | +0.337% | UP |
| 12-25 00:45–01:00 | $49,268.99 | $49,300.60 | +0.064% | UP |
| 12-25 00:30–00:45 | $49,166.96 | $49,268.99 | +0.207% | UP |
| 12-25 00:15–00:30 | $49,109.18 | $49,166.96 | +0.118% | UP |
| 12-25 00:00–00:15 | $49,214.24 | $49,109.18 | -0.213% | DOWN |
| 12-24 23:45–00:00 | $49,307.44 | $49,214.24 | -0.189% | DOWN |
| 12-24 23:30–23:45 | $49,106.94 | $49,307.44 | +0.408% | UP |

## ETH

- Windows on record: 962 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.222%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 01:15–01:30 | $1,565.78 | $1,561.16 | -0.295% | DOWN |
| 12-25 01:00–01:15 | $1,559.69 | $1,565.78 | +0.391% | UP |
| 12-25 00:45–01:00 | $1,558.92 | $1,559.69 | +0.049% | UP |
| 12-25 00:30–00:45 | $1,557.16 | $1,558.92 | +0.113% | UP |
| 12-25 00:15–00:30 | $1,555.98 | $1,557.16 | +0.076% | UP |
| 12-25 00:00–00:15 | $1,560.67 | $1,555.98 | -0.300% | DOWN |
| 12-24 23:45–00:00 | $1,562.43 | $1,560.67 | -0.113% | DOWN |
| 12-24 23:30–23:45 | $1,558.38 | $1,562.43 | +0.260% | UP |

Updated 2026-12-25 01:33 UTC. Data: `data/kalshi/windows15.csv`.
