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

- Windows on record: 1415 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.158%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 18:30–18:45 | $47,806.76 | $47,794.16 | -0.026% | DOWN |
| 12-29 18:15–18:30 | $47,893.52 | $47,806.76 | -0.181% | DOWN |
| 12-29 18:00–18:15 | $48,005.75 | $47,893.52 | -0.234% | DOWN |
| 12-29 17:45–18:00 | $48,029.92 | $48,005.75 | -0.050% | DOWN |
| 12-29 17:30–17:45 | $48,164.36 | $48,029.92 | -0.279% | DOWN |
| 12-29 17:15–17:30 | $48,077.06 | $48,164.36 | +0.182% | UP |
| 12-29 17:00–17:15 | $48,155.14 | $48,077.06 | -0.162% | DOWN |
| 12-29 16:45–17:00 | $48,083.06 | $48,155.14 | +0.150% | UP |

## ETH

- Windows on record: 1415 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 18:30–18:45 | $1,530.37 | $1,528.97 | -0.091% | DOWN |
| 12-29 18:15–18:30 | $1,530.71 | $1,530.37 | -0.022% | DOWN |
| 12-29 18:00–18:15 | $1,532.77 | $1,530.71 | -0.134% | DOWN |
| 12-29 17:45–18:00 | $1,536.41 | $1,532.77 | -0.237% | DOWN |
| 12-29 17:30–17:45 | $1,543.46 | $1,536.41 | -0.457% | DOWN |
| 12-29 17:15–17:30 | $1,540.37 | $1,543.46 | +0.201% | UP |
| 12-29 17:00–17:15 | $1,541.73 | $1,540.37 | -0.088% | DOWN |
| 12-29 16:45–17:00 | $1,540.34 | $1,541.73 | +0.090% | UP |

Updated 2026-12-29 18:54 UTC. Data: `data/kalshi/windows15.csv`.
