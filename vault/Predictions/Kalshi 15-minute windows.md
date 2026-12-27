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

- Windows on record: 1150 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.138%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 00:15–00:30 | $49,375.98 | $49,391.23 | +0.031% | UP |
| 12-27 00:00–00:15 | $49,288.08 | $49,375.98 | +0.178% | UP |
| 12-26 23:45–00:00 | $49,280.95 | $49,288.08 | +0.015% | UP |
| 12-26 23:30–23:45 | $49,264.03 | $49,280.95 | +0.034% | UP |
| 12-26 23:15–23:30 | $49,201.42 | $49,264.03 | +0.127% | UP |
| 12-26 23:00–23:15 | $49,214.24 | $49,201.42 | -0.026% | DOWN |
| 12-26 22:45–23:00 | $49,138.04 | $49,214.24 | +0.155% | UP |
| 12-26 22:30–22:45 | $49,103.25 | $49,138.04 | +0.071% | UP |

## ETH

- Windows on record: 1150 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.146%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 00:15–00:30 | $1,579.38 | $1,580.74 | +0.086% | UP |
| 12-27 00:00–00:15 | $1,577.60 | $1,579.38 | +0.113% | UP |
| 12-26 23:45–00:00 | $1,577.73 | $1,577.60 | -0.008% | DOWN |
| 12-26 23:30–23:45 | $1,576.59 | $1,577.73 | +0.072% | UP |
| 12-26 23:15–23:30 | $1,573.50 | $1,576.59 | +0.196% | UP |
| 12-26 23:00–23:15 | $1,574.77 | $1,573.50 | -0.081% | DOWN |
| 12-26 22:45–23:00 | $1,571.52 | $1,574.77 | +0.207% | UP |
| 12-26 22:30–22:45 | $1,570.66 | $1,571.52 | +0.055% | UP |

Updated 2026-12-27 00:34 UTC. Data: `data/kalshi/windows15.csv`.
