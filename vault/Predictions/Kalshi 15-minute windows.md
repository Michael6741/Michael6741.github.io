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

- Windows on record: 850 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.277%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 19:15–19:30 | $46,961.54 | $47,024.71 | +0.135% | UP |
| 12-23 19:00–19:15 | $46,869.41 | $46,961.54 | +0.197% | UP |
| 12-23 18:45–19:00 | $46,900.16 | $46,869.41 | -0.066% | DOWN |
| 12-23 18:30–18:45 | $46,901.38 | $46,900.16 | -0.003% | DOWN |
| 12-23 18:15–18:30 | $46,831.52 | $46,901.38 | +0.149% | UP |
| 12-23 18:00–18:15 | $46,851.38 | $46,831.52 | -0.042% | DOWN |
| 12-23 17:45–18:00 | $46,958.01 | $46,851.38 | -0.227% | DOWN |
| 12-23 17:30–17:45 | $46,845.80 | $46,958.01 | +0.239% | UP |

## ETH

- Windows on record: 850 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.269%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 19:15–19:30 | $1,513.58 | $1,512.64 | -0.062% | DOWN |
| 12-23 19:00–19:15 | $1,510.31 | $1,513.58 | +0.216% | UP |
| 12-23 18:45–19:00 | $1,510.61 | $1,510.31 | -0.020% | DOWN |
| 12-23 18:30–18:45 | $1,510.22 | $1,510.61 | +0.026% | UP |
| 12-23 18:15–18:30 | $1,511.33 | $1,510.22 | -0.073% | DOWN |
| 12-23 18:00–18:15 | $1,511.29 | $1,511.33 | +0.003% | UP |
| 12-23 17:45–18:00 | $1,513.79 | $1,511.29 | -0.165% | DOWN |
| 12-23 17:30–17:45 | $1,506.32 | $1,513.79 | +0.496% | UP |

Updated 2026-12-23 19:33 UTC. Data: `data/kalshi/windows15.csv`.
