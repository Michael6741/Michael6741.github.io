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

- Windows on record: 774 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.305%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 00:15–00:30 | $47,838.21 | $47,555.94 | -0.590% | DOWN |
| 12-23 00:00–00:15 | $48,001.32 | $47,838.21 | -0.340% | DOWN |
| 12-22 23:45–00:00 | $47,887.64 | $48,001.32 | +0.237% | UP |
| 12-22 23:30–23:45 | $48,160.17 | $47,887.64 | -0.566% | DOWN |
| 12-22 23:15–23:30 | $48,427.19 | $48,160.17 | -0.551% | DOWN |
| 12-22 23:00–23:15 | $48,723.28 | $48,427.19 | -0.608% | DOWN |
| 12-22 22:45–23:00 | $48,354.56 | $48,723.28 | +0.762% | UP |
| 12-22 22:30–22:45 | $48,710.58 | $48,354.56 | -0.731% | DOWN |

## ETH

- Windows on record: 774 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.315%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 00:15–00:30 | $1,539.97 | $1,532.59 | -0.479% | DOWN |
| 12-23 00:00–00:15 | $1,545.99 | $1,539.97 | -0.389% | DOWN |
| 12-22 23:45–00:00 | $1,544.81 | $1,545.99 | +0.076% | UP |
| 12-22 23:30–23:45 | $1,548.99 | $1,544.81 | -0.270% | DOWN |
| 12-22 23:15–23:30 | $1,558.42 | $1,548.99 | -0.605% | DOWN |
| 12-22 23:00–23:15 | $1,564.86 | $1,558.42 | -0.411% | DOWN |
| 12-22 22:45–23:00 | $1,551.98 | $1,564.86 | +0.830% | UP |
| 12-22 22:30–22:45 | $1,565.95 | $1,551.98 | -0.892% | DOWN |

Updated 2026-12-23 00:34 UTC. Data: `data/kalshi/windows15.csv`.
