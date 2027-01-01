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

- Windows on record: 1710 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.148%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 22:15–22:30 | $47,691.80 | $47,825.74 | +0.281% | UP |
| 01-01 22:00–22:15 | $47,798.42 | $47,691.80 | -0.223% | DOWN |
| 01-01 21:45–22:00 | $47,622.29 | $47,798.42 | +0.370% | UP |
| 01-01 21:30–21:45 | $47,850.39 | $47,622.29 | -0.477% | DOWN |
| 01-01 21:15–21:30 | $48,393.61 | $47,850.39 | -1.123% | DOWN |
| 01-01 21:00–21:15 | $48,790.16 | $48,393.61 | -0.813% | DOWN |
| 01-01 20:45–21:00 | $48,863.12 | $48,790.16 | -0.149% | DOWN |
| 01-01 20:30–20:45 | $48,879.30 | $48,863.12 | -0.033% | DOWN |

## ETH

- Windows on record: 1710 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 22:15–22:30 | $1,567.56 | $1,572.42 | +0.310% | UP |
| 01-01 22:00–22:15 | $1,570.13 | $1,567.56 | -0.164% | DOWN |
| 01-01 21:45–22:00 | $1,565.77 | $1,570.13 | +0.279% | UP |
| 01-01 21:30–21:45 | $1,568.54 | $1,565.77 | -0.177% | DOWN |
| 01-01 21:15–21:30 | $1,586.37 | $1,568.54 | -1.124% | DOWN |
| 01-01 21:00–21:15 | $1,602.68 | $1,586.37 | -1.018% | DOWN |
| 01-01 20:45–21:00 | $1,605.37 | $1,602.68 | -0.168% | DOWN |
| 01-01 20:30–20:45 | $1,605.26 | $1,605.37 | +0.007% | UP |

Updated 2027-01-01 22:33 UTC. Data: `data/kalshi/windows15.csv`.
