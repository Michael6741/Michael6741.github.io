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

- Windows on record: 1434 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.155%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 23:15–23:30 | $48,123.31 | $48,062.88 | -0.126% | DOWN |
| 12-29 23:00–23:15 | $48,103.02 | $48,123.31 | +0.042% | UP |
| 12-29 22:45–23:00 | $48,043.81 | $48,103.02 | +0.123% | UP |
| 12-29 22:30–22:45 | $48,177.86 | $48,043.81 | -0.278% | DOWN |
| 12-29 22:15–22:30 | $48,143.25 | $48,177.86 | +0.072% | UP |
| 12-29 22:00–22:15 | $48,084.60 | $48,143.25 | +0.122% | UP |
| 12-29 21:45–22:00 | $47,978.99 | $48,084.60 | +0.220% | UP |
| 12-29 21:30–21:45 | $47,963.67 | $47,978.99 | +0.032% | UP |

## ETH

- Windows on record: 1434 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 40 up (YES) / 56 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 23:15–23:30 | $1,538.07 | $1,535.68 | -0.155% | DOWN |
| 12-29 23:00–23:15 | $1,537.07 | $1,538.07 | +0.065% | UP |
| 12-29 22:45–23:00 | $1,535.87 | $1,537.07 | +0.078% | UP |
| 12-29 22:30–22:45 | $1,541.43 | $1,535.87 | -0.361% | DOWN |
| 12-29 22:15–22:30 | $1,540.27 | $1,541.43 | +0.075% | UP |
| 12-29 22:00–22:15 | $1,538.62 | $1,540.27 | +0.107% | UP |
| 12-29 21:45–22:00 | $1,535.68 | $1,538.62 | +0.191% | UP |
| 12-29 21:30–21:45 | $1,535.92 | $1,535.68 | -0.016% | DOWN |

Updated 2026-12-29 23:33 UTC. Data: `data/kalshi/windows15.csv`.
