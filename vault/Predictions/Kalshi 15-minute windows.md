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

- Windows on record: 654 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 309 up / 345 down (47% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 18:15–18:30 | $44,786.95 | $44,750.30 | -0.082% | DOWN |
| 12-21 18:00–18:15 | $44,813.15 | $44,786.95 | -0.059% | DOWN |
| 12-21 17:45–18:00 | $44,941.16 | $44,813.15 | -0.285% | DOWN |
| 12-21 17:30–17:45 | $44,977.10 | $44,941.16 | -0.080% | DOWN |
| 12-21 17:15–17:30 | $45,023.61 | $44,977.10 | -0.103% | DOWN |
| 12-21 17:00–17:15 | $45,172.11 | $45,023.61 | -0.329% | DOWN |
| 12-21 16:45–17:00 | $45,154.44 | $45,172.11 | +0.039% | UP |
| 12-21 16:30–16:45 | $45,111.19 | $45,154.44 | +0.096% | UP |

## ETH

- Windows on record: 654 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 337 up / 317 down (52% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 18:15–18:30 | $1,479.79 | $1,478.54 | -0.085% | DOWN |
| 12-21 18:00–18:15 | $1,478.21 | $1,479.79 | +0.107% | UP |
| 12-21 17:45–18:00 | $1,480.05 | $1,478.21 | -0.124% | DOWN |
| 12-21 17:30–17:45 | $1,478.06 | $1,480.05 | +0.135% | UP |
| 12-21 17:15–17:30 | $1,477.53 | $1,478.06 | +0.036% | UP |
| 12-21 17:00–17:15 | $1,482.42 | $1,477.53 | -0.330% | DOWN |
| 12-21 16:45–17:00 | $1,478.98 | $1,482.42 | +0.233% | UP |
| 12-21 16:30–16:45 | $1,478.19 | $1,478.98 | +0.053% | UP |

Updated 2026-12-21 18:34 UTC. Data: `data/kalshi/windows15.csv`.
