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

- Windows on record: 1338 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 23:15–23:30 | $48,672.99 | $48,796.73 | +0.254% | UP |
| 12-28 23:00–23:15 | $48,673.83 | $48,672.99 | -0.002% | DOWN |
| 12-28 22:45–23:00 | $48,642.45 | $48,673.83 | +0.065% | UP |
| 12-28 22:30–22:45 | $48,559.43 | $48,642.45 | +0.171% | UP |
| 12-28 22:15–22:30 | $48,633.94 | $48,559.43 | -0.153% | DOWN |
| 12-28 22:00–22:15 | $48,615.20 | $48,633.94 | +0.038% | UP |
| 12-28 21:45–22:00 | $48,714.79 | $48,615.20 | -0.204% | DOWN |
| 12-28 21:30–21:45 | $48,777.16 | $48,714.79 | -0.128% | DOWN |

## ETH

- Windows on record: 1338 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 23:15–23:30 | $1,559.86 | $1,563.86 | +0.256% | UP |
| 12-28 23:00–23:15 | $1,559.02 | $1,559.86 | +0.054% | UP |
| 12-28 22:45–23:00 | $1,557.26 | $1,559.02 | +0.113% | UP |
| 12-28 22:30–22:45 | $1,554.89 | $1,557.26 | +0.152% | UP |
| 12-28 22:15–22:30 | $1,557.50 | $1,554.89 | -0.168% | DOWN |
| 12-28 22:00–22:15 | $1,554.54 | $1,557.50 | +0.190% | UP |
| 12-28 21:45–22:00 | $1,559.91 | $1,554.54 | -0.344% | DOWN |
| 12-28 21:30–21:45 | $1,561.91 | $1,559.91 | -0.128% | DOWN |

Updated 2026-12-28 23:34 UTC. Data: `data/kalshi/windows15.csv`.
