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

- Windows on record: 1076 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.206%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 05:45–06:00 | $48,968.44 | $48,958.68 | -0.020% | DOWN |
| 12-26 05:30–05:45 | $48,934.15 | $48,968.44 | +0.070% | UP |
| 12-26 05:15–05:30 | $48,922.43 | $48,934.15 | +0.024% | UP |
| 12-26 05:00–05:15 | $49,041.18 | $48,922.43 | -0.242% | DOWN |
| 12-26 04:45–05:00 | $48,897.78 | $49,041.18 | +0.293% | UP |
| 12-26 04:30–04:45 | $48,829.46 | $48,897.78 | +0.140% | UP |
| 12-26 04:15–04:30 | $48,907.42 | $48,829.46 | -0.159% | DOWN |
| 12-26 04:00–04:15 | $48,992.34 | $48,907.42 | -0.173% | DOWN |

## ETH

- Windows on record: 1076 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.233%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 05:45–06:00 | $1,558.85 | $1,559.69 | +0.054% | UP |
| 12-26 05:30–05:45 | $1,558.66 | $1,558.85 | +0.012% | UP |
| 12-26 05:15–05:30 | $1,557.30 | $1,558.66 | +0.087% | UP |
| 12-26 05:00–05:15 | $1,559.45 | $1,557.30 | -0.138% | DOWN |
| 12-26 04:45–05:00 | $1,555.63 | $1,559.45 | +0.246% | UP |
| 12-26 04:30–04:45 | $1,554.50 | $1,555.63 | +0.073% | UP |
| 12-26 04:15–04:30 | $1,559.04 | $1,554.50 | -0.291% | DOWN |
| 12-26 04:00–04:15 | $1,561.60 | $1,559.04 | -0.164% | DOWN |

Updated 2026-12-26 06:00 UTC. Data: `data/kalshi/windows15.csv`.
