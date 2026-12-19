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

- Windows on record: 434 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 205 up / 229 down (47% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 11:15–11:30 | $47,127.21 | $47,221.33 | +0.200% | UP |
| 12-19 11:00–11:15 | $47,117.97 | $47,127.21 | +0.020% | UP |
| 12-19 10:45–11:00 | $46,992.61 | $47,117.97 | +0.267% | UP |
| 12-19 10:30–10:45 | $46,874.89 | $46,992.61 | +0.251% | UP |
| 12-19 10:15–10:30 | $46,962.28 | $46,874.89 | -0.186% | DOWN |
| 12-19 10:00–10:15 | $47,030.30 | $46,962.28 | -0.145% | DOWN |
| 12-19 09:45–10:00 | $46,959.67 | $47,030.30 | +0.150% | UP |
| 12-19 09:30–09:45 | $46,975.64 | $46,959.67 | -0.034% | DOWN |

## ETH

- Windows on record: 434 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 223 up / 211 down (51% up)
- Typical move last 24h: ±0.295%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 11:15–11:30 | $1,566.23 | $1,568.76 | +0.162% | UP |
| 12-19 11:00–11:15 | $1,568.02 | $1,566.23 | -0.114% | DOWN |
| 12-19 10:45–11:00 | $1,564.06 | $1,568.02 | +0.253% | UP |
| 12-19 10:30–10:45 | $1,561.08 | $1,564.06 | +0.191% | UP |
| 12-19 10:15–10:30 | $1,565.34 | $1,561.08 | -0.272% | DOWN |
| 12-19 10:00–10:15 | $1,566.90 | $1,565.34 | -0.100% | DOWN |
| 12-19 09:45–10:00 | $1,566.49 | $1,566.90 | +0.026% | UP |
| 12-19 09:30–09:45 | $1,565.95 | $1,566.49 | +0.035% | UP |

Updated 2026-12-19 11:33 UTC. Data: `data/kalshi/windows15.csv`.
