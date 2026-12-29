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

- Windows on record: 1422 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.159%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 20:15–20:30 | $47,864.47 | $47,884.91 | +0.043% | UP |
| 12-29 20:00–20:15 | $47,785.04 | $47,864.47 | +0.166% | UP |
| 12-29 19:45–20:00 | $47,726.75 | $47,785.04 | +0.122% | UP |
| 12-29 19:30–19:45 | $47,726.01 | $47,726.75 | +0.002% | UP |
| 12-29 19:15–19:30 | $47,882.79 | $47,726.01 | -0.327% | DOWN |
| 12-29 19:00–19:15 | $47,905.16 | $47,882.79 | -0.047% | DOWN |
| 12-29 18:45–19:00 | $47,794.16 | $47,905.16 | +0.232% | UP |
| 12-29 18:30–18:45 | $47,806.76 | $47,794.16 | -0.026% | DOWN |

## ETH

- Windows on record: 1422 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 39 up (YES) / 57 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 20:15–20:30 | $1,531.87 | $1,531.83 | -0.003% | DOWN |
| 12-29 20:00–20:15 | $1,529.41 | $1,531.87 | +0.161% | UP |
| 12-29 19:45–20:00 | $1,523.58 | $1,529.41 | +0.383% | UP |
| 12-29 19:30–19:45 | $1,526.32 | $1,523.58 | -0.179% | DOWN |
| 12-29 19:15–19:30 | $1,530.07 | $1,526.32 | -0.245% | DOWN |
| 12-29 19:00–19:15 | $1,532.21 | $1,530.07 | -0.140% | DOWN |
| 12-29 18:45–19:00 | $1,528.97 | $1,532.21 | +0.212% | UP |
| 12-29 18:30–18:45 | $1,530.37 | $1,528.97 | -0.091% | DOWN |

Updated 2026-12-29 20:33 UTC. Data: `data/kalshi/windows15.csv`.
