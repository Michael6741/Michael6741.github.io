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

- Windows on record: 778 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.307%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 01:15–01:30 | $47,348.61 | $47,283.20 | -0.138% | DOWN |
| 12-23 01:00–01:15 | $47,434.23 | $47,348.61 | -0.180% | DOWN |
| 12-23 00:45–01:00 | $47,570.25 | $47,434.23 | -0.286% | DOWN |
| 12-23 00:30–00:45 | $47,555.94 | $47,570.25 | +0.030% | UP |
| 12-23 00:15–00:30 | $47,838.21 | $47,555.94 | -0.590% | DOWN |
| 12-23 00:00–00:15 | $48,001.32 | $47,838.21 | -0.340% | DOWN |
| 12-22 23:45–00:00 | $47,887.64 | $48,001.32 | +0.237% | UP |
| 12-22 23:30–23:45 | $48,160.17 | $47,887.64 | -0.566% | DOWN |

## ETH

- Windows on record: 778 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.319%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 01:15–01:30 | $1,522.96 | $1,522.22 | -0.049% | DOWN |
| 12-23 01:00–01:15 | $1,527.14 | $1,522.96 | -0.274% | DOWN |
| 12-23 00:45–01:00 | $1,534.35 | $1,527.14 | -0.470% | DOWN |
| 12-23 00:30–00:45 | $1,532.59 | $1,534.35 | +0.115% | UP |
| 12-23 00:15–00:30 | $1,539.97 | $1,532.59 | -0.479% | DOWN |
| 12-23 00:00–00:15 | $1,545.99 | $1,539.97 | -0.389% | DOWN |
| 12-22 23:45–00:00 | $1,544.81 | $1,545.99 | +0.076% | UP |
| 12-22 23:30–23:45 | $1,548.99 | $1,544.81 | -0.270% | DOWN |

Updated 2026-12-23 01:39 UTC. Data: `data/kalshi/windows15.csv`.
