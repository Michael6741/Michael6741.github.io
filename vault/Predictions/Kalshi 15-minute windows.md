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

- Windows on record: 1454 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.159%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 04:15–04:30 | $47,809.78 | $47,950.72 | +0.295% | UP |
| 12-30 04:00–04:15 | $47,865.17 | $47,809.78 | -0.116% | DOWN |
| 12-30 03:45–04:00 | $48,084.98 | $47,865.17 | -0.457% | DOWN |
| 12-30 03:30–03:45 | $48,179.34 | $48,084.98 | -0.196% | DOWN |
| 12-30 03:15–03:30 | $48,280.62 | $48,179.34 | -0.210% | DOWN |
| 12-30 03:00–03:15 | $48,168.93 | $48,280.62 | +0.232% | UP |
| 12-30 02:45–03:00 | $48,086.70 | $48,168.93 | +0.171% | UP |
| 12-30 02:30–02:45 | $48,369.35 | $48,086.70 | -0.584% | DOWN |

## ETH

- Windows on record: 1454 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 04:15–04:30 | $1,537.37 | $1,540.97 | +0.234% | UP |
| 12-30 04:00–04:15 | $1,538.03 | $1,537.37 | -0.043% | DOWN |
| 12-30 03:45–04:00 | $1,542.86 | $1,538.03 | -0.313% | DOWN |
| 12-30 03:30–03:45 | $1,544.51 | $1,542.86 | -0.107% | DOWN |
| 12-30 03:15–03:30 | $1,547.52 | $1,544.51 | -0.195% | DOWN |
| 12-30 03:00–03:15 | $1,543.27 | $1,547.52 | +0.275% | UP |
| 12-30 02:45–03:00 | $1,540.55 | $1,543.27 | +0.177% | UP |
| 12-30 02:30–02:45 | $1,547.01 | $1,540.55 | -0.418% | DOWN |

Updated 2026-12-30 04:34 UTC. Data: `data/kalshi/windows15.csv`.
