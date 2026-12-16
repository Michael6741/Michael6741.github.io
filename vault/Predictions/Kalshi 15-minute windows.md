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

- Windows on record: 134 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 60 up / 74 down (45% up)
- Typical move last 24h: ±0.285%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 06:15–06:30 | $44,671.56 | $44,442.17 | -0.513% | DOWN |
| 12-16 06:00–06:15 | $44,707.07 | $44,671.56 | -0.079% | DOWN |
| 12-16 05:45–06:00 | $44,890.32 | $44,707.07 | -0.408% | DOWN |
| 12-16 05:30–05:45 | $44,916.36 | $44,890.32 | -0.058% | DOWN |
| 12-16 05:15–05:30 | $44,986.01 | $44,916.36 | -0.155% | DOWN |
| 12-16 05:00–05:15 | $44,976.18 | $44,986.01 | +0.022% | UP |
| 12-16 04:45–05:00 | $44,885.99 | $44,976.18 | +0.201% | UP |
| 12-16 04:30–04:45 | $44,993.81 | $44,885.99 | -0.240% | DOWN |

## ETH

- Windows on record: 134 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 65 up / 69 down (49% up)
- Typical move last 24h: ±0.273%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 06:15–06:30 | $1,402.61 | $1,396.04 | -0.468% | DOWN |
| 12-16 06:00–06:15 | $1,404.11 | $1,402.61 | -0.107% | DOWN |
| 12-16 05:45–06:00 | $1,408.36 | $1,404.11 | -0.302% | DOWN |
| 12-16 05:30–05:45 | $1,407.52 | $1,408.36 | +0.060% | UP |
| 12-16 05:15–05:30 | $1,407.03 | $1,407.52 | +0.035% | UP |
| 12-16 05:00–05:15 | $1,407.73 | $1,407.03 | -0.050% | DOWN |
| 12-16 04:45–05:00 | $1,403.96 | $1,407.73 | +0.269% | UP |
| 12-16 04:30–04:45 | $1,405.66 | $1,403.96 | -0.121% | DOWN |

Updated 2026-12-16 06:33 UTC. Data: `data/kalshi/windows15.csv`.
