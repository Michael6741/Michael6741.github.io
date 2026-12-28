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

- Windows on record: 1318 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 18:15–18:30 | $48,503.69 | $48,537.30 | +0.069% | UP |
| 12-28 18:00–18:15 | $48,544.87 | $48,503.69 | -0.085% | DOWN |
| 12-28 17:45–18:00 | $48,562.76 | $48,544.87 | -0.037% | DOWN |
| 12-28 17:30–17:45 | $48,577.93 | $48,562.76 | -0.031% | DOWN |
| 12-28 17:15–17:30 | $48,566.30 | $48,577.93 | +0.024% | UP |
| 12-28 17:00–17:15 | $48,558.08 | $48,566.30 | +0.017% | UP |
| 12-28 16:45–17:00 | $48,371.62 | $48,558.08 | +0.386% | UP |
| 12-28 16:30–16:45 | $48,247.19 | $48,371.62 | +0.258% | UP |

## ETH

- Windows on record: 1318 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 18:15–18:30 | $1,541.05 | $1,543.11 | +0.134% | UP |
| 12-28 18:00–18:15 | $1,542.21 | $1,541.05 | -0.075% | DOWN |
| 12-28 17:45–18:00 | $1,543.32 | $1,542.21 | -0.072% | DOWN |
| 12-28 17:30–17:45 | $1,544.67 | $1,543.32 | -0.087% | DOWN |
| 12-28 17:15–17:30 | $1,544.83 | $1,544.67 | -0.010% | DOWN |
| 12-28 17:00–17:15 | $1,544.48 | $1,544.83 | +0.023% | UP |
| 12-28 16:45–17:00 | $1,539.40 | $1,544.48 | +0.330% | UP |
| 12-28 16:30–16:45 | $1,533.41 | $1,539.40 | +0.391% | UP |

Updated 2026-12-28 18:34 UTC. Data: `data/kalshi/windows15.csv`.
