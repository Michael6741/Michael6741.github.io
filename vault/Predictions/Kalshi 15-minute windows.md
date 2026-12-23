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

- Windows on record: 794 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 329 up / 343 down (49% up)
- Typical move last 24h: ±0.300%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 05:15–05:30 | $47,113.23 | $46,967.31 | -0.310% | DOWN |
| 12-23 05:00–05:15 | $47,193.78 | $47,113.23 | -0.171% | DOWN |
| 12-23 04:45–05:00 | $47,254.92 | $47,193.78 | -0.129% | DOWN |
| 12-23 04:30–04:45 | $47,118.71 | $47,254.92 | +0.289% | UP |
| 12-23 04:15–04:30 | $47,010.62 | $47,118.71 | +0.230% | UP |
| 12-23 04:00–04:15 | $46,979.80 | $47,010.62 | +0.066% | UP |
| 12-23 03:45–04:00 | $46,980.47 | $46,979.80 | -0.001% | DOWN |
| 12-23 03:30–03:45 | $46,962.13 | $46,980.47 | +0.039% | UP |

## ETH

- Windows on record: 794 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.307%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 05:15–05:30 | $1,521.06 | $1,516.31 | -0.312% | DOWN |
| 12-23 05:00–05:15 | $1,522.65 | $1,521.06 | -0.104% | DOWN |
| 12-23 04:45–05:00 | $1,525.72 | $1,522.65 | -0.201% | DOWN |
| 12-23 04:30–04:45 | $1,522.25 | $1,525.72 | +0.228% | UP |
| 12-23 04:15–04:30 | $1,517.73 | $1,522.25 | +0.298% | UP |
| 12-23 04:00–04:15 | $1,516.22 | $1,517.73 | +0.100% | UP |
| 12-23 03:45–04:00 | $1,515.00 | $1,516.22 | +0.081% | UP |
| 12-23 03:30–03:45 | $1,513.96 | $1,515.00 | +0.069% | UP |

Updated 2026-12-23 05:33 UTC. Data: `data/kalshi/windows15.csv`.
