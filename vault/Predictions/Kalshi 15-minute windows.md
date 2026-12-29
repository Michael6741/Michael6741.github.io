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

- Windows on record: 1410 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.153%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 17:15–17:30 | $48,077.06 | $48,164.36 | +0.182% | UP |
| 12-29 17:00–17:15 | $48,155.14 | $48,077.06 | -0.162% | DOWN |
| 12-29 16:45–17:00 | $48,083.06 | $48,155.14 | +0.150% | UP |
| 12-29 16:30–16:45 | $48,060.33 | $48,083.06 | +0.047% | UP |
| 12-29 16:15–16:30 | $47,977.53 | $48,060.33 | +0.173% | UP |
| 12-29 16:00–16:15 | $48,237.09 | $47,977.53 | -0.538% | DOWN |
| 12-29 15:45–16:00 | $48,156.40 | $48,237.09 | +0.168% | UP |
| 12-29 15:30–15:45 | $48,138.96 | $48,156.40 | +0.036% | UP |

## ETH

- Windows on record: 1410 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 17:15–17:30 | $1,540.37 | $1,543.46 | +0.201% | UP |
| 12-29 17:00–17:15 | $1,541.73 | $1,540.37 | -0.088% | DOWN |
| 12-29 16:45–17:00 | $1,540.34 | $1,541.73 | +0.090% | UP |
| 12-29 16:30–16:45 | $1,540.64 | $1,540.34 | -0.019% | DOWN |
| 12-29 16:15–16:30 | $1,535.45 | $1,540.64 | +0.338% | UP |
| 12-29 16:00–16:15 | $1,543.21 | $1,535.45 | -0.503% | DOWN |
| 12-29 15:45–16:00 | $1,541.51 | $1,543.21 | +0.110% | UP |
| 12-29 15:30–15:45 | $1,543.27 | $1,541.51 | -0.114% | DOWN |

Updated 2026-12-29 17:33 UTC. Data: `data/kalshi/windows15.csv`.
