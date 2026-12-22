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

- Windows on record: 702 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 324 up / 348 down (48% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 06:15–06:30 | $44,817.19 | $44,896.56 | +0.177% | UP |
| 12-22 06:00–06:15 | $44,755.71 | $44,817.19 | +0.137% | UP |
| 12-22 05:45–06:00 | $44,876.24 | $44,755.71 | -0.269% | DOWN |
| 12-22 05:30–05:45 | $45,009.90 | $44,876.24 | -0.297% | DOWN |
| 12-22 05:15–05:30 | $45,586.79 | $45,009.90 | -1.266% | DOWN |
| 12-22 05:00–05:15 | $45,561.95 | $45,586.79 | +0.054% | UP |
| 12-22 04:45–05:00 | $45,627.73 | $45,561.95 | -0.144% | DOWN |
| 12-22 04:30–04:45 | $45,677.55 | $45,627.73 | -0.109% | DOWN |

## ETH

- Windows on record: 702 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.236%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 06:15–06:30 | $1,462.09 | $1,463.01 | +0.063% | UP |
| 12-22 06:00–06:15 | $1,458.93 | $1,462.09 | +0.217% | UP |
| 12-22 05:45–06:00 | $1,464.33 | $1,458.93 | -0.369% | DOWN |
| 12-22 05:30–05:45 | $1,467.87 | $1,464.33 | -0.241% | DOWN |
| 12-22 05:15–05:30 | $1,490.81 | $1,467.87 | -1.539% | DOWN |
| 12-22 05:00–05:15 | $1,489.06 | $1,490.81 | +0.117% | UP |
| 12-22 04:45–05:00 | $1,494.36 | $1,489.06 | -0.355% | DOWN |
| 12-22 04:30–04:45 | $1,499.88 | $1,494.36 | -0.368% | DOWN |

Updated 2026-12-22 06:33 UTC. Data: `data/kalshi/windows15.csv`.
