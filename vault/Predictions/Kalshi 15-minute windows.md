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

- Windows on record: 1426 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.155%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 21:15–21:30 | $47,973.32 | $47,963.67 | -0.020% | DOWN |
| 12-29 21:00–21:15 | $47,894.92 | $47,973.32 | +0.164% | UP |
| 12-29 20:45–21:00 | $47,906.33 | $47,894.92 | -0.024% | DOWN |
| 12-29 20:30–20:45 | $47,884.91 | $47,906.33 | +0.045% | UP |
| 12-29 20:15–20:30 | $47,864.47 | $47,884.91 | +0.043% | UP |
| 12-29 20:00–20:15 | $47,785.04 | $47,864.47 | +0.166% | UP |
| 12-29 19:45–20:00 | $47,726.75 | $47,785.04 | +0.122% | UP |
| 12-29 19:30–19:45 | $47,726.01 | $47,726.75 | +0.002% | UP |

## ETH

- Windows on record: 1426 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 40 up (YES) / 56 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 21:15–21:30 | $1,535.10 | $1,535.92 | +0.053% | UP |
| 12-29 21:00–21:15 | $1,533.08 | $1,535.10 | +0.132% | UP |
| 12-29 20:45–21:00 | $1,532.90 | $1,533.08 | +0.012% | UP |
| 12-29 20:30–20:45 | $1,531.83 | $1,532.90 | +0.070% | UP |
| 12-29 20:15–20:30 | $1,531.87 | $1,531.83 | -0.003% | DOWN |
| 12-29 20:00–20:15 | $1,529.41 | $1,531.87 | +0.161% | UP |
| 12-29 19:45–20:00 | $1,523.58 | $1,529.41 | +0.383% | UP |
| 12-29 19:30–19:45 | $1,526.32 | $1,523.58 | -0.179% | DOWN |

Updated 2026-12-29 21:33 UTC. Data: `data/kalshi/windows15.csv`.
