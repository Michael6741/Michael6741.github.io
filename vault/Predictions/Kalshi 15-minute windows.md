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

- Windows on record: 802 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 330 up / 342 down (49% up)
- Typical move last 24h: ±0.295%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 07:15–07:30 | $47,284.26 | $47,345.88 | +0.130% | UP |
| 12-23 07:00–07:15 | $47,227.07 | $47,284.26 | +0.121% | UP |
| 12-23 06:45–07:00 | $47,101.14 | $47,227.07 | +0.267% | UP |
| 12-23 06:30–06:45 | $47,199.77 | $47,101.14 | -0.209% | DOWN |
| 12-23 06:15–06:30 | $47,101.95 | $47,199.77 | +0.208% | UP |
| 12-23 06:00–06:15 | $47,052.21 | $47,101.95 | +0.106% | UP |
| 12-23 05:45–06:00 | $47,018.63 | $47,052.21 | +0.071% | UP |
| 12-23 05:30–05:45 | $46,967.31 | $47,018.63 | +0.109% | UP |

## ETH

- Windows on record: 802 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.299%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 07:15–07:30 | $1,521.55 | $1,526.24 | +0.308% | UP |
| 12-23 07:00–07:15 | $1,521.82 | $1,521.55 | -0.018% | DOWN |
| 12-23 06:45–07:00 | $1,519.48 | $1,521.82 | +0.154% | UP |
| 12-23 06:30–06:45 | $1,524.33 | $1,519.48 | -0.318% | DOWN |
| 12-23 06:15–06:30 | $1,520.45 | $1,524.33 | +0.255% | UP |
| 12-23 06:00–06:15 | $1,520.41 | $1,520.45 | +0.003% | UP |
| 12-23 05:45–06:00 | $1,520.29 | $1,520.41 | +0.008% | UP |
| 12-23 05:30–05:45 | $1,516.31 | $1,520.29 | +0.263% | UP |

Updated 2026-12-23 07:33 UTC. Data: `data/kalshi/windows15.csv`.
