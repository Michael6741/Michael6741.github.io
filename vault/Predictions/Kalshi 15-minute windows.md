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

- Windows on record: 438 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 206 up / 232 down (47% up)
- Typical move last 24h: ±0.249%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 12:15–12:30 | $47,141.77 | $47,077.67 | -0.136% | DOWN |
| 12-19 12:00–12:15 | $47,190.39 | $47,141.77 | -0.103% | DOWN |
| 12-19 11:45–12:00 | $47,165.85 | $47,190.39 | +0.052% | UP |
| 12-19 11:30–11:45 | $47,221.33 | $47,165.85 | -0.117% | DOWN |
| 12-19 11:15–11:30 | $47,127.21 | $47,221.33 | +0.200% | UP |
| 12-19 11:00–11:15 | $47,117.97 | $47,127.21 | +0.020% | UP |
| 12-19 10:45–11:00 | $46,992.61 | $47,117.97 | +0.267% | UP |
| 12-19 10:30–10:45 | $46,874.89 | $46,992.61 | +0.251% | UP |

## ETH

- Windows on record: 438 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 223 up / 215 down (51% up)
- Typical move last 24h: ±0.297%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 12:15–12:30 | $1,562.04 | $1,560.45 | -0.102% | DOWN |
| 12-19 12:00–12:15 | $1,562.35 | $1,562.04 | -0.020% | DOWN |
| 12-19 11:45–12:00 | $1,565.98 | $1,562.35 | -0.232% | DOWN |
| 12-19 11:30–11:45 | $1,568.76 | $1,565.98 | -0.177% | DOWN |
| 12-19 11:15–11:30 | $1,566.23 | $1,568.76 | +0.162% | UP |
| 12-19 11:00–11:15 | $1,568.02 | $1,566.23 | -0.114% | DOWN |
| 12-19 10:45–11:00 | $1,564.06 | $1,568.02 | +0.253% | UP |
| 12-19 10:30–10:45 | $1,561.08 | $1,564.06 | +0.191% | UP |

Updated 2026-12-19 12:34 UTC. Data: `data/kalshi/windows15.csv`.
