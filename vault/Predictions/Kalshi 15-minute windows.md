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

- Windows on record: 899 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 07:30–07:45 | $47,787.67 | $47,753.20 | -0.072% | DOWN |
| 12-24 07:15–07:30 | $47,698.76 | $47,787.67 | +0.186% | UP |
| 12-24 07:00–07:15 | $47,570.98 | $47,698.76 | +0.269% | UP |
| 12-24 06:45–07:00 | $47,748.96 | $47,570.98 | -0.373% | DOWN |
| 12-24 06:30–06:45 | $47,796.60 | $47,748.96 | -0.100% | DOWN |
| 12-24 06:15–06:30 | $47,765.08 | $47,796.60 | +0.066% | UP |
| 12-24 06:00–06:15 | $47,711.64 | $47,765.08 | +0.112% | UP |
| 12-24 05:45–06:00 | $47,491.52 | $47,711.64 | +0.464% | UP |

## ETH

- Windows on record: 899 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.186%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 07:30–07:45 | $1,549.86 | $1,550.69 | +0.054% | UP |
| 12-24 07:15–07:30 | $1,542.41 | $1,549.86 | +0.483% | UP |
| 12-24 07:00–07:15 | $1,539.32 | $1,542.41 | +0.201% | UP |
| 12-24 06:45–07:00 | $1,544.88 | $1,539.32 | -0.360% | DOWN |
| 12-24 06:30–06:45 | $1,545.69 | $1,544.88 | -0.052% | DOWN |
| 12-24 06:15–06:30 | $1,544.73 | $1,545.69 | +0.062% | UP |
| 12-24 06:00–06:15 | $1,543.53 | $1,544.73 | +0.078% | UP |
| 12-24 05:45–06:00 | $1,538.76 | $1,543.53 | +0.310% | UP |

Updated 2026-12-24 09:34 UTC. Data: `data/kalshi/windows15.csv`.
