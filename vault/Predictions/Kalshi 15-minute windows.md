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

- Windows on record: 426 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 200 up / 226 down (47% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 09:15–09:30 | $46,946.48 | $46,975.64 | +0.062% | UP |
| 12-19 09:00–09:15 | $46,989.97 | $46,946.48 | -0.093% | DOWN |
| 12-19 08:45–09:00 | $47,094.08 | $46,989.97 | -0.221% | DOWN |
| 12-19 08:30–08:45 | $47,221.53 | $47,094.08 | -0.270% | DOWN |
| 12-19 08:15–08:30 | $47,286.97 | $47,221.53 | -0.138% | DOWN |
| 12-19 08:00–08:15 | $47,218.20 | $47,286.97 | +0.146% | UP |
| 12-19 07:45–08:00 | $47,074.23 | $47,218.20 | +0.306% | UP |
| 12-19 07:30–07:45 | $47,105.12 | $47,074.23 | -0.066% | DOWN |

## ETH

- Windows on record: 426 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 218 up / 208 down (51% up)
- Typical move last 24h: ±0.302%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 09:15–09:30 | $1,563.73 | $1,565.95 | +0.142% | UP |
| 12-19 09:00–09:15 | $1,566.79 | $1,563.73 | -0.195% | DOWN |
| 12-19 08:45–09:00 | $1,576.14 | $1,566.79 | -0.593% | DOWN |
| 12-19 08:30–08:45 | $1,576.89 | $1,576.14 | -0.048% | DOWN |
| 12-19 08:15–08:30 | $1,582.74 | $1,576.89 | -0.370% | DOWN |
| 12-19 08:00–08:15 | $1,574.99 | $1,582.74 | +0.492% | UP |
| 12-19 07:45–08:00 | $1,569.22 | $1,574.99 | +0.368% | UP |
| 12-19 07:30–07:45 | $1,565.39 | $1,569.22 | +0.245% | UP |

Updated 2026-12-19 09:33 UTC. Data: `data/kalshi/windows15.csv`.
