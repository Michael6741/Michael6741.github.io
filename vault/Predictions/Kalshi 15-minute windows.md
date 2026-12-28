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

- Windows on record: 1302 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 14:15–14:30 | $48,558.83 | $48,374.43 | -0.380% | DOWN |
| 12-28 14:00–14:15 | $48,558.84 | $48,558.83 | -0.000% | DOWN |
| 12-28 13:45–14:00 | $48,832.95 | $48,558.84 | -0.561% | DOWN |
| 12-28 13:30–13:45 | $48,509.03 | $48,832.95 | +0.668% | UP |
| 12-28 13:15–13:30 | $48,296.73 | $48,509.03 | +0.440% | UP |
| 12-28 13:00–13:15 | $48,269.15 | $48,296.73 | +0.057% | UP |
| 12-28 12:45–13:00 | $48,295.39 | $48,269.15 | -0.054% | DOWN |
| 12-28 12:30–12:45 | $48,128.87 | $48,295.39 | +0.346% | UP |

## ETH

- Windows on record: 1302 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 14:15–14:30 | $1,541.84 | $1,534.77 | -0.459% | DOWN |
| 12-28 14:00–14:15 | $1,541.33 | $1,541.84 | +0.033% | UP |
| 12-28 13:45–14:00 | $1,547.87 | $1,541.33 | -0.422% | DOWN |
| 12-28 13:30–13:45 | $1,538.70 | $1,547.87 | +0.596% | UP |
| 12-28 13:15–13:30 | $1,536.21 | $1,538.70 | +0.162% | UP |
| 12-28 13:00–13:15 | $1,533.81 | $1,536.21 | +0.157% | UP |
| 12-28 12:45–13:00 | $1,534.43 | $1,533.81 | -0.040% | DOWN |
| 12-28 12:30–12:45 | $1,530.04 | $1,534.43 | +0.287% | UP |

Updated 2026-12-28 14:35 UTC. Data: `data/kalshi/windows15.csv`.
