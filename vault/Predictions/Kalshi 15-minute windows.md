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

- Windows on record: 674 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 319 up / 353 down (47% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 23:15–23:30 | $44,960.58 | $44,887.71 | -0.162% | DOWN |
| 12-21 23:00–23:15 | $45,064.27 | $44,960.58 | -0.230% | DOWN |
| 12-21 22:45–23:00 | $45,069.48 | $45,064.27 | -0.012% | DOWN |
| 12-21 22:30–22:45 | $44,943.93 | $45,069.48 | +0.279% | UP |
| 12-21 22:15–22:30 | $44,928.71 | $44,943.93 | +0.034% | UP |
| 12-21 22:00–22:15 | $44,868.46 | $44,928.71 | +0.134% | UP |
| 12-21 21:45–22:00 | $44,781.27 | $44,868.46 | +0.195% | UP |
| 12-21 21:30–21:45 | $44,785.85 | $44,781.27 | -0.010% | DOWN |

## ETH

- Windows on record: 674 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 23:15–23:30 | $1,478.99 | $1,480.44 | +0.098% | UP |
| 12-21 23:00–23:15 | $1,483.30 | $1,478.99 | -0.291% | DOWN |
| 12-21 22:45–23:00 | $1,486.47 | $1,483.30 | -0.213% | DOWN |
| 12-21 22:30–22:45 | $1,483.10 | $1,486.47 | +0.227% | UP |
| 12-21 22:15–22:30 | $1,477.32 | $1,483.10 | +0.391% | UP |
| 12-21 22:00–22:15 | $1,475.95 | $1,477.32 | +0.093% | UP |
| 12-21 21:45–22:00 | $1,472.44 | $1,475.95 | +0.238% | UP |
| 12-21 21:30–21:45 | $1,472.66 | $1,472.44 | -0.015% | DOWN |

Updated 2026-12-21 23:33 UTC. Data: `data/kalshi/windows15.csv`.
