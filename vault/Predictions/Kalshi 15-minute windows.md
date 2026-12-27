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

- Windows on record: 1218 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.121%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 17:15–17:30 | $49,879.54 | $49,875.59 | -0.008% | DOWN |
| 12-27 17:00–17:15 | $49,873.33 | $49,879.54 | +0.013% | UP |
| 12-27 16:45–17:00 | $49,884.23 | $49,873.33 | -0.022% | DOWN |
| 12-27 16:30–16:45 | $49,837.74 | $49,884.23 | +0.093% | UP |
| 12-27 16:15–16:30 | $49,967.53 | $49,837.74 | -0.260% | DOWN |
| 12-27 16:00–16:15 | $49,899.43 | $49,967.53 | +0.137% | UP |
| 12-27 15:45–16:00 | $49,867.02 | $49,899.43 | +0.065% | UP |
| 12-27 15:30–15:45 | $49,932.76 | $49,867.02 | -0.132% | DOWN |

## ETH

- Windows on record: 1218 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 363 up / 309 down (54% up)
- Typical move last 24h: ±0.134%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 17:15–17:30 | $1,594.50 | $1,595.92 | +0.089% | UP |
| 12-27 17:00–17:15 | $1,594.70 | $1,594.50 | -0.013% | DOWN |
| 12-27 16:45–17:00 | $1,594.57 | $1,594.70 | +0.008% | UP |
| 12-27 16:30–16:45 | $1,593.62 | $1,594.57 | +0.060% | UP |
| 12-27 16:15–16:30 | $1,598.40 | $1,593.62 | -0.299% | DOWN |
| 12-27 16:00–16:15 | $1,597.50 | $1,598.40 | +0.056% | UP |
| 12-27 15:45–16:00 | $1,594.06 | $1,597.50 | +0.216% | UP |
| 12-27 15:30–15:45 | $1,595.71 | $1,594.06 | -0.103% | DOWN |

Updated 2026-12-27 17:34 UTC. Data: `data/kalshi/windows15.csv`.
