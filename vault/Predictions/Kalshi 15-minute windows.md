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

- Windows on record: 918 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 335 up / 337 down (50% up)
- Typical move last 24h: ±0.155%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 14:15–14:30 | $48,514.02 | $48,329.31 | -0.381% | DOWN |
| 12-24 14:00–14:15 | $48,544.45 | $48,514.02 | -0.063% | DOWN |
| 12-24 13:45–14:00 | $48,631.91 | $48,544.45 | -0.180% | DOWN |
| 12-24 13:30–13:45 | $48,590.74 | $48,631.91 | +0.085% | UP |
| 12-24 13:15–13:30 | $48,493.61 | $48,590.74 | +0.200% | UP |
| 12-24 13:00–13:15 | $48,456.28 | $48,493.61 | +0.077% | UP |
| 12-24 12:45–13:00 | $48,442.01 | $48,456.28 | +0.029% | UP |
| 12-24 12:30–12:45 | $48,332.10 | $48,442.01 | +0.227% | UP |

## ETH

- Windows on record: 918 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 14:15–14:30 | $1,569.73 | $1,564.19 | -0.353% | DOWN |
| 12-24 14:00–14:15 | $1,566.84 | $1,569.73 | +0.184% | UP |
| 12-24 13:45–14:00 | $1,570.30 | $1,566.84 | -0.220% | DOWN |
| 12-24 13:30–13:45 | $1,568.13 | $1,570.30 | +0.138% | UP |
| 12-24 13:15–13:30 | $1,566.70 | $1,568.13 | +0.091% | UP |
| 12-24 13:00–13:15 | $1,568.17 | $1,566.70 | -0.094% | DOWN |
| 12-24 12:45–13:00 | $1,566.23 | $1,568.17 | +0.124% | UP |
| 12-24 12:30–12:45 | $1,563.77 | $1,566.23 | +0.157% | UP |

Updated 2026-12-24 14:35 UTC. Data: `data/kalshi/windows15.csv`.
