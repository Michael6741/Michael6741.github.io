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

- Windows on record: 1442 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.151%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 01:15–01:30 | $47,986.81 | $48,154.15 | +0.349% | UP |
| 12-30 01:00–01:15 | $48,137.45 | $47,986.81 | -0.313% | DOWN |
| 12-30 00:45–01:00 | $48,130.20 | $48,137.45 | +0.015% | UP |
| 12-30 00:30–00:45 | $48,056.66 | $48,130.20 | +0.153% | UP |
| 12-30 00:15–00:30 | $48,049.12 | $48,056.66 | +0.016% | UP |
| 12-30 00:00–00:15 | $48,033.34 | $48,049.12 | +0.033% | UP |
| 12-29 23:45–00:00 | $48,033.73 | $48,033.34 | -0.001% | DOWN |
| 12-29 23:30–23:45 | $48,062.88 | $48,033.73 | -0.061% | DOWN |

## ETH

- Windows on record: 1442 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.158%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 01:15–01:30 | $1,534.25 | $1,541.38 | +0.465% | UP |
| 12-30 01:00–01:15 | $1,539.86 | $1,534.25 | -0.364% | DOWN |
| 12-30 00:45–01:00 | $1,541.36 | $1,539.86 | -0.097% | DOWN |
| 12-30 00:30–00:45 | $1,538.97 | $1,541.36 | +0.155% | UP |
| 12-30 00:15–00:30 | $1,536.63 | $1,538.97 | +0.152% | UP |
| 12-30 00:00–00:15 | $1,536.36 | $1,536.63 | +0.018% | UP |
| 12-29 23:45–00:00 | $1,536.11 | $1,536.36 | +0.016% | UP |
| 12-29 23:30–23:45 | $1,535.68 | $1,536.11 | +0.028% | UP |

Updated 2026-12-30 01:33 UTC. Data: `data/kalshi/windows15.csv`.
