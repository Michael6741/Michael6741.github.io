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

- Windows on record: 886 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 04:15–04:30 | $47,138.22 | $47,175.62 | +0.079% | UP |
| 12-24 04:00–04:15 | $47,116.96 | $47,138.22 | +0.045% | UP |
| 12-24 03:45–04:00 | $46,994.79 | $47,116.96 | +0.260% | UP |
| 12-24 03:30–03:45 | $47,024.58 | $46,994.79 | -0.063% | DOWN |
| 12-24 03:15–03:30 | $47,089.71 | $47,024.58 | -0.138% | DOWN |
| 12-24 03:00–03:15 | $47,108.62 | $47,089.71 | -0.040% | DOWN |
| 12-24 02:45–03:00 | $47,125.63 | $47,108.62 | -0.036% | DOWN |
| 12-24 02:30–02:45 | $47,160.72 | $47,125.63 | -0.074% | DOWN |

## ETH

- Windows on record: 886 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 355 up / 317 down (53% up)
- Typical move last 24h: ±0.187%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 04:15–04:30 | $1,527.80 | $1,531.13 | +0.218% | UP |
| 12-24 04:00–04:15 | $1,528.19 | $1,527.80 | -0.025% | DOWN |
| 12-24 03:45–04:00 | $1,525.09 | $1,528.19 | +0.203% | UP |
| 12-24 03:30–03:45 | $1,529.03 | $1,525.09 | -0.258% | DOWN |
| 12-24 03:15–03:30 | $1,529.96 | $1,529.03 | -0.061% | DOWN |
| 12-24 03:00–03:15 | $1,532.42 | $1,529.96 | -0.161% | DOWN |
| 12-24 02:45–03:00 | $1,529.88 | $1,532.42 | +0.166% | UP |
| 12-24 02:30–02:45 | $1,531.71 | $1,529.88 | -0.119% | DOWN |

Updated 2026-12-24 04:33 UTC. Data: `data/kalshi/windows15.csv`.
