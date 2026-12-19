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

- Windows on record: 458 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 217 up / 241 down (47% up)
- Typical move last 24h: ±0.186%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 17:15–17:30 | $46,974.81 | $46,760.32 | -0.457% | DOWN |
| 12-19 17:00–17:15 | $47,122.62 | $46,974.81 | -0.314% | DOWN |
| 12-19 16:45–17:00 | $47,179.55 | $47,122.62 | -0.121% | DOWN |
| 12-19 16:30–16:45 | $47,162.51 | $47,179.55 | +0.036% | UP |
| 12-19 16:15–16:30 | $47,160.03 | $47,162.51 | +0.005% | UP |
| 12-19 16:00–16:15 | $47,226.08 | $47,160.03 | -0.140% | DOWN |
| 12-19 15:45–16:00 | $47,364.86 | $47,226.08 | -0.293% | DOWN |
| 12-19 15:30–15:45 | $47,353.51 | $47,364.86 | +0.024% | UP |

## ETH

- Windows on record: 458 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 232 up / 226 down (51% up)
- Typical move last 24h: ±0.240%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 17:15–17:30 | $1,557.24 | $1,538.61 | -1.196% | DOWN |
| 12-19 17:00–17:15 | $1,560.53 | $1,557.24 | -0.211% | DOWN |
| 12-19 16:45–17:00 | $1,563.04 | $1,560.53 | -0.161% | DOWN |
| 12-19 16:30–16:45 | $1,561.48 | $1,563.04 | +0.100% | UP |
| 12-19 16:15–16:30 | $1,560.59 | $1,561.48 | +0.057% | UP |
| 12-19 16:00–16:15 | $1,561.80 | $1,560.59 | -0.077% | DOWN |
| 12-19 15:45–16:00 | $1,563.49 | $1,561.80 | -0.108% | DOWN |
| 12-19 15:30–15:45 | $1,564.87 | $1,563.49 | -0.088% | DOWN |

Updated 2026-12-19 17:33 UTC. Data: `data/kalshi/windows15.csv`.
