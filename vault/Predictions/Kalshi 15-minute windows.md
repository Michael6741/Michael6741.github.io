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

- Windows on record: 1214 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.122%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 16:15–16:30 | $49,967.53 | $49,837.74 | -0.260% | DOWN |
| 12-27 16:00–16:15 | $49,899.43 | $49,967.53 | +0.137% | UP |
| 12-27 15:45–16:00 | $49,867.02 | $49,899.43 | +0.065% | UP |
| 12-27 15:30–15:45 | $49,932.76 | $49,867.02 | -0.132% | DOWN |
| 12-27 15:15–15:30 | $49,797.99 | $49,932.76 | +0.271% | UP |
| 12-27 15:00–15:15 | $49,805.59 | $49,797.99 | -0.015% | DOWN |
| 12-27 14:45–15:00 | $49,871.12 | $49,805.59 | -0.131% | DOWN |
| 12-27 14:30–14:45 | $49,738.87 | $49,871.12 | +0.266% | UP |

## ETH

- Windows on record: 1214 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 362 up / 310 down (54% up)
- Typical move last 24h: ±0.135%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 16:15–16:30 | $1,598.40 | $1,593.62 | -0.299% | DOWN |
| 12-27 16:00–16:15 | $1,597.50 | $1,598.40 | +0.056% | UP |
| 12-27 15:45–16:00 | $1,594.06 | $1,597.50 | +0.216% | UP |
| 12-27 15:30–15:45 | $1,595.71 | $1,594.06 | -0.103% | DOWN |
| 12-27 15:15–15:30 | $1,592.95 | $1,595.71 | +0.173% | UP |
| 12-27 15:00–15:15 | $1,592.96 | $1,592.95 | -0.001% | DOWN |
| 12-27 14:45–15:00 | $1,594.55 | $1,592.96 | -0.100% | DOWN |
| 12-27 14:30–14:45 | $1,594.25 | $1,594.55 | +0.019% | UP |

Updated 2026-12-27 16:33 UTC. Data: `data/kalshi/windows15.csv`.
