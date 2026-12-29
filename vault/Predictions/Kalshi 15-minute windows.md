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

- Windows on record: 1418 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.161%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 19:15–19:30 | $47,882.79 | $47,726.01 | -0.327% | DOWN |
| 12-29 19:00–19:15 | $47,905.16 | $47,882.79 | -0.047% | DOWN |
| 12-29 18:45–19:00 | $47,794.16 | $47,905.16 | +0.232% | UP |
| 12-29 18:30–18:45 | $47,806.76 | $47,794.16 | -0.026% | DOWN |
| 12-29 18:15–18:30 | $47,893.52 | $47,806.76 | -0.181% | DOWN |
| 12-29 18:00–18:15 | $48,005.75 | $47,893.52 | -0.234% | DOWN |
| 12-29 17:45–18:00 | $48,029.92 | $48,005.75 | -0.050% | DOWN |
| 12-29 17:30–17:45 | $48,164.36 | $48,029.92 | -0.279% | DOWN |

## ETH

- Windows on record: 1418 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.172%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 19:15–19:30 | $1,530.07 | $1,526.32 | -0.245% | DOWN |
| 12-29 19:00–19:15 | $1,532.21 | $1,530.07 | -0.140% | DOWN |
| 12-29 18:45–19:00 | $1,528.97 | $1,532.21 | +0.212% | UP |
| 12-29 18:30–18:45 | $1,530.37 | $1,528.97 | -0.091% | DOWN |
| 12-29 18:15–18:30 | $1,530.71 | $1,530.37 | -0.022% | DOWN |
| 12-29 18:00–18:15 | $1,532.77 | $1,530.71 | -0.134% | DOWN |
| 12-29 17:45–18:00 | $1,536.41 | $1,532.77 | -0.237% | DOWN |
| 12-29 17:30–17:45 | $1,543.46 | $1,536.41 | -0.457% | DOWN |

Updated 2026-12-29 19:33 UTC. Data: `data/kalshi/windows15.csv`.
