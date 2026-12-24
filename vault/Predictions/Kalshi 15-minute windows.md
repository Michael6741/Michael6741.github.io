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

- Windows on record: 894 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 06:15–06:30 | $47,765.08 | $47,796.60 | +0.066% | UP |
| 12-24 06:00–06:15 | $47,711.64 | $47,765.08 | +0.112% | UP |
| 12-24 05:45–06:00 | $47,491.52 | $47,711.64 | +0.464% | UP |
| 12-24 05:30–05:45 | $47,392.63 | $47,491.52 | +0.209% | UP |
| 12-24 05:15–05:30 | $47,186.76 | $47,392.63 | +0.436% | UP |
| 12-24 05:00–05:15 | $47,158.23 | $47,186.76 | +0.060% | UP |
| 12-24 04:45–05:00 | $47,140.29 | $47,158.23 | +0.038% | UP |
| 12-24 04:30–04:45 | $47,175.62 | $47,140.29 | -0.075% | DOWN |

## ETH

- Windows on record: 894 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 06:15–06:30 | $1,544.73 | $1,545.69 | +0.062% | UP |
| 12-24 06:00–06:15 | $1,543.53 | $1,544.73 | +0.078% | UP |
| 12-24 05:45–06:00 | $1,538.76 | $1,543.53 | +0.310% | UP |
| 12-24 05:30–05:45 | $1,538.75 | $1,538.76 | +0.001% | UP |
| 12-24 05:15–05:30 | $1,532.15 | $1,538.75 | +0.431% | UP |
| 12-24 05:00–05:15 | $1,530.43 | $1,532.15 | +0.112% | UP |
| 12-24 04:45–05:00 | $1,530.58 | $1,530.43 | -0.010% | DOWN |
| 12-24 04:30–04:45 | $1,531.13 | $1,530.58 | -0.036% | DOWN |

Updated 2026-12-24 06:33 UTC. Data: `data/kalshi/windows15.csv`.
