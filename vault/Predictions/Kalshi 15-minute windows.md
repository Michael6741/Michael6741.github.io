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

- Windows on record: 656 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 311 up / 345 down (47% up)
- Typical move last 24h: ±0.195%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 18:45–19:00 | $44,766.81 | $44,795.22 | +0.064% | UP |
| 12-21 18:30–18:45 | $44,750.30 | $44,766.81 | +0.037% | UP |
| 12-21 18:15–18:30 | $44,786.95 | $44,750.30 | -0.082% | DOWN |
| 12-21 18:00–18:15 | $44,813.15 | $44,786.95 | -0.059% | DOWN |
| 12-21 17:45–18:00 | $44,941.16 | $44,813.15 | -0.285% | DOWN |
| 12-21 17:30–17:45 | $44,977.10 | $44,941.16 | -0.080% | DOWN |
| 12-21 17:15–17:30 | $45,023.61 | $44,977.10 | -0.103% | DOWN |
| 12-21 17:00–17:15 | $45,172.11 | $45,023.61 | -0.329% | DOWN |

## ETH

- Windows on record: 656 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 337 up / 319 down (51% up)
- Typical move last 24h: ±0.210%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 18:45–19:00 | $1,478.45 | $1,473.95 | -0.304% | DOWN |
| 12-21 18:30–18:45 | $1,478.54 | $1,478.45 | -0.006% | DOWN |
| 12-21 18:15–18:30 | $1,479.79 | $1,478.54 | -0.085% | DOWN |
| 12-21 18:00–18:15 | $1,478.21 | $1,479.79 | +0.107% | UP |
| 12-21 17:45–18:00 | $1,480.05 | $1,478.21 | -0.124% | DOWN |
| 12-21 17:30–17:45 | $1,478.06 | $1,480.05 | +0.135% | UP |
| 12-21 17:15–17:30 | $1,477.53 | $1,478.06 | +0.036% | UP |
| 12-21 17:00–17:15 | $1,482.42 | $1,477.53 | -0.330% | DOWN |

Updated 2026-12-21 19:04 UTC. Data: `data/kalshi/windows15.csv`.
