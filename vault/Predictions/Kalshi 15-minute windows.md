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

- Windows on record: 1282 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 09:15–09:30 | $48,137.35 | $48,317.50 | +0.374% | UP |
| 12-28 09:00–09:15 | $48,173.19 | $48,137.35 | -0.074% | DOWN |
| 12-28 08:45–09:00 | $48,133.66 | $48,173.19 | +0.082% | UP |
| 12-28 08:30–08:45 | $47,941.05 | $48,133.66 | +0.402% | UP |
| 12-28 08:15–08:30 | $47,952.42 | $47,941.05 | -0.024% | DOWN |
| 12-28 08:00–08:15 | $47,965.05 | $47,952.42 | -0.026% | DOWN |
| 12-28 07:45–08:00 | $47,773.61 | $47,965.05 | +0.401% | UP |
| 12-28 07:30–07:45 | $47,868.00 | $47,773.61 | -0.197% | DOWN |

## ETH

- Windows on record: 1282 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.195%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 09:15–09:30 | $1,531.99 | $1,536.40 | +0.288% | UP |
| 12-28 09:00–09:15 | $1,532.42 | $1,531.99 | -0.028% | DOWN |
| 12-28 08:45–09:00 | $1,534.45 | $1,532.42 | -0.132% | DOWN |
| 12-28 08:30–08:45 | $1,529.34 | $1,534.45 | +0.334% | UP |
| 12-28 08:15–08:30 | $1,528.82 | $1,529.34 | +0.034% | UP |
| 12-28 08:00–08:15 | $1,529.88 | $1,528.82 | -0.069% | DOWN |
| 12-28 07:45–08:00 | $1,525.49 | $1,529.88 | +0.288% | UP |
| 12-28 07:30–07:45 | $1,530.57 | $1,525.49 | -0.332% | DOWN |

Updated 2026-12-28 09:33 UTC. Data: `data/kalshi/windows15.csv`.
