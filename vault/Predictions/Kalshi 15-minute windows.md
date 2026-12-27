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

- Windows on record: 1210 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.119%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 15:15–15:30 | $49,797.99 | $49,932.76 | +0.271% | UP |
| 12-27 15:00–15:15 | $49,805.59 | $49,797.99 | -0.015% | DOWN |
| 12-27 14:45–15:00 | $49,871.12 | $49,805.59 | -0.131% | DOWN |
| 12-27 14:30–14:45 | $49,738.87 | $49,871.12 | +0.266% | UP |
| 12-27 14:15–14:30 | $49,773.19 | $49,738.87 | -0.069% | DOWN |
| 12-27 14:00–14:15 | $49,561.96 | $49,773.19 | +0.426% | UP |
| 12-27 13:45–14:00 | $49,414.90 | $49,561.96 | +0.298% | UP |
| 12-27 13:30–13:45 | $49,805.56 | $49,414.90 | -0.784% | DOWN |

## ETH

- Windows on record: 1210 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.133%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 15:15–15:30 | $1,592.95 | $1,595.71 | +0.173% | UP |
| 12-27 15:00–15:15 | $1,592.96 | $1,592.95 | -0.001% | DOWN |
| 12-27 14:45–15:00 | $1,594.55 | $1,592.96 | -0.100% | DOWN |
| 12-27 14:30–14:45 | $1,594.25 | $1,594.55 | +0.019% | UP |
| 12-27 14:15–14:30 | $1,592.16 | $1,594.25 | +0.131% | UP |
| 12-27 14:00–14:15 | $1,585.14 | $1,592.16 | +0.443% | UP |
| 12-27 13:45–14:00 | $1,577.02 | $1,585.14 | +0.515% | UP |
| 12-27 13:30–13:45 | $1,593.72 | $1,577.02 | -1.048% | DOWN |

Updated 2026-12-27 15:34 UTC. Data: `data/kalshi/windows15.csv`.
