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

- Windows on record: 210 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 98 up / 112 down (47% up)
- Typical move last 24h: ±0.257%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 01:15–01:30 | $44,552.49 | $44,629.16 | +0.172% | UP |
| 12-17 01:00–01:15 | $44,318.00 | $44,552.49 | +0.529% | UP |
| 12-17 00:45–01:00 | $44,415.70 | $44,318.00 | -0.220% | DOWN |
| 12-17 00:30–00:45 | $44,094.24 | $44,415.70 | +0.729% | UP |
| 12-17 00:15–00:30 | $43,977.54 | $44,094.24 | +0.265% | UP |
| 12-17 00:00–00:15 | $43,980.29 | $43,977.54 | -0.006% | DOWN |
| 12-16 23:45–00:00 | $43,894.70 | $43,980.29 | +0.195% | UP |
| 12-16 23:30–23:45 | $43,977.39 | $43,894.70 | -0.188% | DOWN |

## ETH

- Windows on record: 210 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 106 up / 104 down (50% up)
- Typical move last 24h: ±0.269%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 01:15–01:30 | $1,377.62 | $1,380.36 | +0.199% | UP |
| 12-17 01:00–01:15 | $1,369.07 | $1,377.62 | +0.625% | UP |
| 12-17 00:45–01:00 | $1,371.29 | $1,369.07 | -0.162% | DOWN |
| 12-17 00:30–00:45 | $1,361.79 | $1,371.29 | +0.698% | UP |
| 12-17 00:15–00:30 | $1,357.34 | $1,361.79 | +0.328% | UP |
| 12-17 00:00–00:15 | $1,359.01 | $1,357.34 | -0.123% | DOWN |
| 12-16 23:45–00:00 | $1,353.81 | $1,359.01 | +0.384% | UP |
| 12-16 23:30–23:45 | $1,355.84 | $1,353.81 | -0.150% | DOWN |

Updated 2026-12-17 01:33 UTC. Data: `data/kalshi/windows15.csv`.
