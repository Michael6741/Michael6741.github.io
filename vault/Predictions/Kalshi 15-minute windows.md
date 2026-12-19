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

- Windows on record: 430 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 201 up / 229 down (47% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 10:15–10:30 | $46,962.28 | $46,874.89 | -0.186% | DOWN |
| 12-19 10:00–10:15 | $47,030.30 | $46,962.28 | -0.145% | DOWN |
| 12-19 09:45–10:00 | $46,959.67 | $47,030.30 | +0.150% | UP |
| 12-19 09:30–09:45 | $46,975.64 | $46,959.67 | -0.034% | DOWN |
| 12-19 09:15–09:30 | $46,946.48 | $46,975.64 | +0.062% | UP |
| 12-19 09:00–09:15 | $46,989.97 | $46,946.48 | -0.093% | DOWN |
| 12-19 08:45–09:00 | $47,094.08 | $46,989.97 | -0.221% | DOWN |
| 12-19 08:30–08:45 | $47,221.53 | $47,094.08 | -0.270% | DOWN |

## ETH

- Windows on record: 430 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 220 up / 210 down (51% up)
- Typical move last 24h: ±0.300%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 10:15–10:30 | $1,565.34 | $1,561.08 | -0.272% | DOWN |
| 12-19 10:00–10:15 | $1,566.90 | $1,565.34 | -0.100% | DOWN |
| 12-19 09:45–10:00 | $1,566.49 | $1,566.90 | +0.026% | UP |
| 12-19 09:30–09:45 | $1,565.95 | $1,566.49 | +0.035% | UP |
| 12-19 09:15–09:30 | $1,563.73 | $1,565.95 | +0.142% | UP |
| 12-19 09:00–09:15 | $1,566.79 | $1,563.73 | -0.195% | DOWN |
| 12-19 08:45–09:00 | $1,576.14 | $1,566.79 | -0.593% | DOWN |
| 12-19 08:30–08:45 | $1,576.89 | $1,576.14 | -0.048% | DOWN |

Updated 2026-12-19 10:34 UTC. Data: `data/kalshi/windows15.csv`.
