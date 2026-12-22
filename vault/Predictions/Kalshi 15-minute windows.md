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

- Windows on record: 698 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 323 up / 349 down (48% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 05:15–05:30 | $45,586.79 | $45,009.90 | -1.266% | DOWN |
| 12-22 05:00–05:15 | $45,561.95 | $45,586.79 | +0.054% | UP |
| 12-22 04:45–05:00 | $45,627.73 | $45,561.95 | -0.144% | DOWN |
| 12-22 04:30–04:45 | $45,677.55 | $45,627.73 | -0.109% | DOWN |
| 12-22 04:15–04:30 | $45,839.23 | $45,677.55 | -0.353% | DOWN |
| 12-22 04:00–04:15 | $45,761.22 | $45,839.23 | +0.171% | UP |
| 12-22 03:45–04:00 | $45,666.16 | $45,761.22 | +0.208% | UP |
| 12-22 03:30–03:45 | $45,609.56 | $45,666.16 | +0.124% | UP |

## ETH

- Windows on record: 698 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.237%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 05:15–05:30 | $1,490.81 | $1,467.87 | -1.539% | DOWN |
| 12-22 05:00–05:15 | $1,489.06 | $1,490.81 | +0.117% | UP |
| 12-22 04:45–05:00 | $1,494.36 | $1,489.06 | -0.355% | DOWN |
| 12-22 04:30–04:45 | $1,499.88 | $1,494.36 | -0.368% | DOWN |
| 12-22 04:15–04:30 | $1,506.12 | $1,499.88 | -0.414% | DOWN |
| 12-22 04:00–04:15 | $1,506.29 | $1,506.12 | -0.011% | DOWN |
| 12-22 03:45–04:00 | $1,504.52 | $1,506.29 | +0.118% | UP |
| 12-22 03:30–03:45 | $1,505.39 | $1,504.52 | -0.058% | DOWN |

Updated 2026-12-22 05:34 UTC. Data: `data/kalshi/windows15.csv`.
