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

- Windows on record: 798 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 329 up / 343 down (49% up)
- Typical move last 24h: ±0.296%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 06:15–06:30 | $47,101.95 | $47,199.77 | +0.208% | UP |
| 12-23 06:00–06:15 | $47,052.21 | $47,101.95 | +0.106% | UP |
| 12-23 05:45–06:00 | $47,018.63 | $47,052.21 | +0.071% | UP |
| 12-23 05:30–05:45 | $46,967.31 | $47,018.63 | +0.109% | UP |
| 12-23 05:15–05:30 | $47,113.23 | $46,967.31 | -0.310% | DOWN |
| 12-23 05:00–05:15 | $47,193.78 | $47,113.23 | -0.171% | DOWN |
| 12-23 04:45–05:00 | $47,254.92 | $47,193.78 | -0.129% | DOWN |
| 12-23 04:30–04:45 | $47,118.71 | $47,254.92 | +0.289% | UP |

## ETH

- Windows on record: 798 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.304%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 06:15–06:30 | $1,520.45 | $1,524.33 | +0.255% | UP |
| 12-23 06:00–06:15 | $1,520.41 | $1,520.45 | +0.003% | UP |
| 12-23 05:45–06:00 | $1,520.29 | $1,520.41 | +0.008% | UP |
| 12-23 05:30–05:45 | $1,516.31 | $1,520.29 | +0.263% | UP |
| 12-23 05:15–05:30 | $1,521.06 | $1,516.31 | -0.312% | DOWN |
| 12-23 05:00–05:15 | $1,522.65 | $1,521.06 | -0.104% | DOWN |
| 12-23 04:45–05:00 | $1,525.72 | $1,522.65 | -0.201% | DOWN |
| 12-23 04:30–04:45 | $1,522.25 | $1,525.72 | +0.228% | UP |

Updated 2026-12-23 06:33 UTC. Data: `data/kalshi/windows15.csv`.
