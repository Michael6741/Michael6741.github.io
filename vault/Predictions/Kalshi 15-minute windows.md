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

- Windows on record: 1358 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 04:15–04:30 | $49,176.11 | $49,163.76 | -0.025% | DOWN |
| 12-29 04:00–04:15 | $49,083.75 | $49,176.11 | +0.188% | UP |
| 12-29 03:45–04:00 | $49,141.13 | $49,083.75 | -0.117% | DOWN |
| 12-29 03:30–03:45 | $48,916.95 | $49,141.13 | +0.458% | UP |
| 12-29 03:15–03:30 | $48,844.48 | $48,916.95 | +0.148% | UP |
| 12-29 03:00–03:15 | $48,818.47 | $48,844.48 | +0.053% | UP |
| 12-29 02:45–03:00 | $48,940.41 | $48,818.47 | -0.249% | DOWN |
| 12-29 02:30–02:45 | $48,938.76 | $48,940.41 | +0.003% | UP |

## ETH

- Windows on record: 1358 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.190%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 04:15–04:30 | $1,580.76 | $1,580.25 | -0.032% | DOWN |
| 12-29 04:00–04:15 | $1,581.35 | $1,580.76 | -0.037% | DOWN |
| 12-29 03:45–04:00 | $1,584.37 | $1,581.35 | -0.191% | DOWN |
| 12-29 03:30–03:45 | $1,576.97 | $1,584.37 | +0.469% | UP |
| 12-29 03:15–03:30 | $1,575.54 | $1,576.97 | +0.091% | UP |
| 12-29 03:00–03:15 | $1,571.73 | $1,575.54 | +0.242% | UP |
| 12-29 02:45–03:00 | $1,573.30 | $1,571.73 | -0.100% | DOWN |
| 12-29 02:30–02:45 | $1,573.13 | $1,573.30 | +0.011% | UP |

Updated 2026-12-29 04:34 UTC. Data: `data/kalshi/windows15.csv`.
