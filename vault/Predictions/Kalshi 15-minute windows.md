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

- Windows on record: 1082 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 07:15–07:30 | $48,954.73 | $48,975.14 | +0.042% | UP |
| 12-26 07:00–07:15 | $48,922.46 | $48,954.73 | +0.066% | UP |
| 12-26 06:45–07:00 | $48,918.58 | $48,922.46 | +0.008% | UP |
| 12-26 06:30–06:45 | $48,928.50 | $48,918.58 | -0.020% | DOWN |
| 12-26 06:15–06:30 | $48,900.61 | $48,928.50 | +0.057% | UP |
| 12-26 06:00–06:15 | $48,958.68 | $48,900.61 | -0.119% | DOWN |
| 12-26 05:45–06:00 | $48,968.44 | $48,958.68 | -0.020% | DOWN |
| 12-26 05:30–05:45 | $48,934.15 | $48,968.44 | +0.070% | UP |

## ETH

- Windows on record: 1082 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.227%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 07:15–07:30 | $1,559.08 | $1,558.74 | -0.022% | DOWN |
| 12-26 07:00–07:15 | $1,557.50 | $1,559.08 | +0.101% | UP |
| 12-26 06:45–07:00 | $1,556.93 | $1,557.50 | +0.037% | UP |
| 12-26 06:30–06:45 | $1,557.73 | $1,556.93 | -0.051% | DOWN |
| 12-26 06:15–06:30 | $1,557.88 | $1,557.73 | -0.010% | DOWN |
| 12-26 06:00–06:15 | $1,559.69 | $1,557.88 | -0.116% | DOWN |
| 12-26 05:45–06:00 | $1,558.85 | $1,559.69 | +0.054% | UP |
| 12-26 05:30–05:45 | $1,558.66 | $1,558.85 | +0.012% | UP |

Updated 2026-12-26 07:33 UTC. Data: `data/kalshi/windows15.csv`.
