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

- Windows on record: 1438 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.151%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 00:15–00:30 | $48,049.12 | $48,056.66 | +0.016% | UP |
| 12-30 00:00–00:15 | $48,033.34 | $48,049.12 | +0.033% | UP |
| 12-29 23:45–00:00 | $48,033.73 | $48,033.34 | -0.001% | DOWN |
| 12-29 23:30–23:45 | $48,062.88 | $48,033.73 | -0.061% | DOWN |
| 12-29 23:15–23:30 | $48,123.31 | $48,062.88 | -0.126% | DOWN |
| 12-29 23:00–23:15 | $48,103.02 | $48,123.31 | +0.042% | UP |
| 12-29 22:45–23:00 | $48,043.81 | $48,103.02 | +0.123% | UP |
| 12-29 22:30–22:45 | $48,177.86 | $48,043.81 | -0.278% | DOWN |

## ETH

- Windows on record: 1438 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.158%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 00:15–00:30 | $1,536.63 | $1,538.97 | +0.152% | UP |
| 12-30 00:00–00:15 | $1,536.36 | $1,536.63 | +0.018% | UP |
| 12-29 23:45–00:00 | $1,536.11 | $1,536.36 | +0.016% | UP |
| 12-29 23:30–23:45 | $1,535.68 | $1,536.11 | +0.028% | UP |
| 12-29 23:15–23:30 | $1,538.07 | $1,535.68 | -0.155% | DOWN |
| 12-29 23:00–23:15 | $1,537.07 | $1,538.07 | +0.065% | UP |
| 12-29 22:45–23:00 | $1,535.87 | $1,537.07 | +0.078% | UP |
| 12-29 22:30–22:45 | $1,541.43 | $1,535.87 | -0.361% | DOWN |

Updated 2026-12-30 00:34 UTC. Data: `data/kalshi/windows15.csv`.
