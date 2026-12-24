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

- Windows on record: 890 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.160%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 05:15–05:30 | $47,186.76 | $47,392.63 | +0.436% | UP |
| 12-24 05:00–05:15 | $47,158.23 | $47,186.76 | +0.060% | UP |
| 12-24 04:45–05:00 | $47,140.29 | $47,158.23 | +0.038% | UP |
| 12-24 04:30–04:45 | $47,175.62 | $47,140.29 | -0.075% | DOWN |
| 12-24 04:15–04:30 | $47,138.22 | $47,175.62 | +0.079% | UP |
| 12-24 04:00–04:15 | $47,116.96 | $47,138.22 | +0.045% | UP |
| 12-24 03:45–04:00 | $46,994.79 | $47,116.96 | +0.260% | UP |
| 12-24 03:30–03:45 | $47,024.58 | $46,994.79 | -0.063% | DOWN |

## ETH

- Windows on record: 890 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 05:15–05:30 | $1,532.15 | $1,538.75 | +0.431% | UP |
| 12-24 05:00–05:15 | $1,530.43 | $1,532.15 | +0.112% | UP |
| 12-24 04:45–05:00 | $1,530.58 | $1,530.43 | -0.010% | DOWN |
| 12-24 04:30–04:45 | $1,531.13 | $1,530.58 | -0.036% | DOWN |
| 12-24 04:15–04:30 | $1,527.80 | $1,531.13 | +0.218% | UP |
| 12-24 04:00–04:15 | $1,528.19 | $1,527.80 | -0.025% | DOWN |
| 12-24 03:45–04:00 | $1,525.09 | $1,528.19 | +0.203% | UP |
| 12-24 03:30–03:45 | $1,529.03 | $1,525.09 | -0.258% | DOWN |

Updated 2026-12-24 05:33 UTC. Data: `data/kalshi/windows15.csv`.
