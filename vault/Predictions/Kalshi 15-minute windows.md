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

- Windows on record: 1406 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.155%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 16:15–16:30 | $47,977.53 | $48,060.33 | +0.173% | UP |
| 12-29 16:00–16:15 | $48,237.09 | $47,977.53 | -0.538% | DOWN |
| 12-29 15:45–16:00 | $48,156.40 | $48,237.09 | +0.168% | UP |
| 12-29 15:30–15:45 | $48,138.96 | $48,156.40 | +0.036% | UP |
| 12-29 15:15–15:30 | $48,169.58 | $48,138.96 | -0.064% | DOWN |
| 12-29 15:00–15:15 | $48,344.33 | $48,169.58 | -0.361% | DOWN |
| 12-29 14:45–15:00 | $48,244.11 | $48,344.33 | +0.208% | UP |
| 12-29 14:30–14:45 | $48,321.42 | $48,244.11 | -0.160% | DOWN |

## ETH

- Windows on record: 1406 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.170%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 16:15–16:30 | $1,535.45 | $1,540.64 | +0.338% | UP |
| 12-29 16:00–16:15 | $1,543.21 | $1,535.45 | -0.503% | DOWN |
| 12-29 15:45–16:00 | $1,541.51 | $1,543.21 | +0.110% | UP |
| 12-29 15:30–15:45 | $1,543.27 | $1,541.51 | -0.114% | DOWN |
| 12-29 15:15–15:30 | $1,543.41 | $1,543.27 | -0.009% | DOWN |
| 12-29 15:00–15:15 | $1,550.51 | $1,543.41 | -0.458% | DOWN |
| 12-29 14:45–15:00 | $1,548.30 | $1,550.51 | +0.143% | UP |
| 12-29 14:30–14:45 | $1,550.55 | $1,548.30 | -0.145% | DOWN |

Updated 2026-12-29 16:33 UTC. Data: `data/kalshi/windows15.csv`.
