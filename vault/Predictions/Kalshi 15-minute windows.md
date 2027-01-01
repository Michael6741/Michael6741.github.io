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

- Windows on record: 1706 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.140%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 21:15–21:30 | $48,393.61 | $47,850.39 | -1.123% | DOWN |
| 01-01 21:00–21:15 | $48,790.16 | $48,393.61 | -0.813% | DOWN |
| 01-01 20:45–21:00 | $48,863.12 | $48,790.16 | -0.149% | DOWN |
| 01-01 20:30–20:45 | $48,879.30 | $48,863.12 | -0.033% | DOWN |
| 01-01 20:15–20:30 | $49,003.33 | $48,879.30 | -0.253% | DOWN |
| 01-01 20:00–20:15 | $49,036.31 | $49,003.33 | -0.067% | DOWN |
| 01-01 19:45–20:00 | $49,081.81 | $49,036.31 | -0.093% | DOWN |
| 01-01 19:30–19:45 | $49,046.63 | $49,081.81 | +0.072% | UP |

## ETH

- Windows on record: 1706 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.176%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 21:15–21:30 | $1,586.37 | $1,568.54 | -1.124% | DOWN |
| 01-01 21:00–21:15 | $1,602.68 | $1,586.37 | -1.018% | DOWN |
| 01-01 20:45–21:00 | $1,605.37 | $1,602.68 | -0.168% | DOWN |
| 01-01 20:30–20:45 | $1,605.26 | $1,605.37 | +0.007% | UP |
| 01-01 20:15–20:30 | $1,609.45 | $1,605.26 | -0.260% | DOWN |
| 01-01 20:00–20:15 | $1,609.42 | $1,609.45 | +0.002% | UP |
| 01-01 19:45–20:00 | $1,612.93 | $1,609.42 | -0.218% | DOWN |
| 01-01 19:30–19:45 | $1,610.43 | $1,612.93 | +0.155% | UP |

Updated 2027-01-01 21:34 UTC. Data: `data/kalshi/windows15.csv`.
