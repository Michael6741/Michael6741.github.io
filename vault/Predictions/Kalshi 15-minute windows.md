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

- Windows on record: 958 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.225%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 00:15–00:30 | $49,109.18 | $49,166.96 | +0.118% | UP |
| 12-25 00:00–00:15 | $49,214.24 | $49,109.18 | -0.213% | DOWN |
| 12-24 23:45–00:00 | $49,307.44 | $49,214.24 | -0.189% | DOWN |
| 12-24 23:30–23:45 | $49,106.94 | $49,307.44 | +0.408% | UP |
| 12-24 23:15–23:30 | $49,131.50 | $49,106.94 | -0.050% | DOWN |
| 12-24 23:00–23:15 | $49,032.55 | $49,131.50 | +0.202% | UP |
| 12-24 22:45–23:00 | $48,916.99 | $49,032.55 | +0.236% | UP |
| 12-24 22:30–22:45 | $49,378.80 | $48,916.99 | -0.935% | DOWN |

## ETH

- Windows on record: 958 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.223%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 00:15–00:30 | $1,555.98 | $1,557.16 | +0.076% | UP |
| 12-25 00:00–00:15 | $1,560.67 | $1,555.98 | -0.300% | DOWN |
| 12-24 23:45–00:00 | $1,562.43 | $1,560.67 | -0.113% | DOWN |
| 12-24 23:30–23:45 | $1,558.38 | $1,562.43 | +0.260% | UP |
| 12-24 23:15–23:30 | $1,559.17 | $1,558.38 | -0.051% | DOWN |
| 12-24 23:00–23:15 | $1,556.28 | $1,559.17 | +0.186% | UP |
| 12-24 22:45–23:00 | $1,553.09 | $1,556.28 | +0.205% | UP |
| 12-24 22:30–22:45 | $1,564.99 | $1,553.09 | -0.760% | DOWN |

Updated 2026-12-25 00:34 UTC. Data: `data/kalshi/windows15.csv`.
