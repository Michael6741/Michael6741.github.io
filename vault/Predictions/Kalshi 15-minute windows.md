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

- Windows on record: 902 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.161%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 10:15–10:30 | $48,229.34 | $48,252.75 | +0.049% | UP |
| 12-24 10:00–10:15 | $48,201.70 | $48,229.34 | +0.057% | UP |
| 12-24 07:45–08:00 | $47,753.20 | $47,760.14 | +0.015% | UP |
| 12-24 07:30–07:45 | $47,787.67 | $47,753.20 | -0.072% | DOWN |
| 12-24 07:15–07:30 | $47,698.76 | $47,787.67 | +0.186% | UP |
| 12-24 07:00–07:15 | $47,570.98 | $47,698.76 | +0.269% | UP |
| 12-24 06:45–07:00 | $47,748.96 | $47,570.98 | -0.373% | DOWN |
| 12-24 06:30–06:45 | $47,796.60 | $47,748.96 | -0.100% | DOWN |

## ETH

- Windows on record: 902 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 10:15–10:30 | $1,569.70 | $1,568.12 | -0.101% | DOWN |
| 12-24 10:00–10:15 | $1,571.60 | $1,569.70 | -0.121% | DOWN |
| 12-24 07:45–08:00 | $1,550.69 | $1,552.27 | +0.102% | UP |
| 12-24 07:30–07:45 | $1,549.86 | $1,550.69 | +0.054% | UP |
| 12-24 07:15–07:30 | $1,542.41 | $1,549.86 | +0.483% | UP |
| 12-24 07:00–07:15 | $1,539.32 | $1,542.41 | +0.201% | UP |
| 12-24 06:45–07:00 | $1,544.88 | $1,539.32 | -0.360% | DOWN |
| 12-24 06:30–06:45 | $1,545.69 | $1,544.88 | -0.052% | DOWN |

Updated 2026-12-24 10:34 UTC. Data: `data/kalshi/windows15.csv`.
