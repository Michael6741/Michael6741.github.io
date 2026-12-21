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

- Windows on record: 658 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 311 up / 347 down (47% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 19:15–19:30 | $44,772.88 | $44,705.46 | -0.151% | DOWN |
| 12-21 19:00–19:15 | $44,795.22 | $44,772.88 | -0.050% | DOWN |
| 12-21 18:45–19:00 | $44,766.81 | $44,795.22 | +0.064% | UP |
| 12-21 18:30–18:45 | $44,750.30 | $44,766.81 | +0.037% | UP |
| 12-21 18:15–18:30 | $44,786.95 | $44,750.30 | -0.082% | DOWN |
| 12-21 18:00–18:15 | $44,813.15 | $44,786.95 | -0.059% | DOWN |
| 12-21 17:45–18:00 | $44,941.16 | $44,813.15 | -0.285% | DOWN |
| 12-21 17:30–17:45 | $44,977.10 | $44,941.16 | -0.080% | DOWN |

## ETH

- Windows on record: 658 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 338 up / 320 down (51% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 19:15–19:30 | $1,477.76 | $1,474.59 | -0.214% | DOWN |
| 12-21 19:00–19:15 | $1,473.95 | $1,477.76 | +0.259% | UP |
| 12-21 18:45–19:00 | $1,478.45 | $1,473.95 | -0.304% | DOWN |
| 12-21 18:30–18:45 | $1,478.54 | $1,478.45 | -0.006% | DOWN |
| 12-21 18:15–18:30 | $1,479.79 | $1,478.54 | -0.085% | DOWN |
| 12-21 18:00–18:15 | $1,478.21 | $1,479.79 | +0.107% | UP |
| 12-21 17:45–18:00 | $1,480.05 | $1,478.21 | -0.124% | DOWN |
| 12-21 17:30–17:45 | $1,478.06 | $1,480.05 | +0.135% | UP |

Updated 2026-12-21 19:34 UTC. Data: `data/kalshi/windows15.csv`.
