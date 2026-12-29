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

- Windows on record: 1430 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.154%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 22:15–22:30 | $48,143.25 | $48,177.86 | +0.072% | UP |
| 12-29 22:00–22:15 | $48,084.60 | $48,143.25 | +0.122% | UP |
| 12-29 21:45–22:00 | $47,978.99 | $48,084.60 | +0.220% | UP |
| 12-29 21:30–21:45 | $47,963.67 | $47,978.99 | +0.032% | UP |
| 12-29 21:15–21:30 | $47,973.32 | $47,963.67 | -0.020% | DOWN |
| 12-29 21:00–21:15 | $47,894.92 | $47,973.32 | +0.164% | UP |
| 12-29 20:45–21:00 | $47,906.33 | $47,894.92 | -0.024% | DOWN |
| 12-29 20:30–20:45 | $47,884.91 | $47,906.33 | +0.045% | UP |

## ETH

- Windows on record: 1430 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 22:15–22:30 | $1,540.27 | $1,541.43 | +0.075% | UP |
| 12-29 22:00–22:15 | $1,538.62 | $1,540.27 | +0.107% | UP |
| 12-29 21:45–22:00 | $1,535.68 | $1,538.62 | +0.191% | UP |
| 12-29 21:30–21:45 | $1,535.92 | $1,535.68 | -0.016% | DOWN |
| 12-29 21:15–21:30 | $1,535.10 | $1,535.92 | +0.053% | UP |
| 12-29 21:00–21:15 | $1,533.08 | $1,535.10 | +0.132% | UP |
| 12-29 20:45–21:00 | $1,532.90 | $1,533.08 | +0.012% | UP |
| 12-29 20:30–20:45 | $1,531.83 | $1,532.90 | +0.070% | UP |

Updated 2026-12-29 22:33 UTC. Data: `data/kalshi/windows15.csv`.
