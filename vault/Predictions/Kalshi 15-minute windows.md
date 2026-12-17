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

- Windows on record: 214 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 99 up / 115 down (46% up)
- Typical move last 24h: ±0.276%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 02:15–02:30 | $44,823.93 | $44,755.71 | -0.152% | DOWN |
| 12-17 02:00–02:15 | $44,979.54 | $44,823.93 | -0.346% | DOWN |
| 12-17 01:45–02:00 | $45,220.12 | $44,979.54 | -0.532% | DOWN |
| 12-17 01:30–01:45 | $44,629.16 | $45,220.12 | +1.324% | UP |
| 12-17 01:15–01:30 | $44,552.49 | $44,629.16 | +0.172% | UP |
| 12-17 01:00–01:15 | $44,318.00 | $44,552.49 | +0.529% | UP |
| 12-17 00:45–01:00 | $44,415.70 | $44,318.00 | -0.220% | DOWN |
| 12-17 00:30–00:45 | $44,094.24 | $44,415.70 | +0.729% | UP |

## ETH

- Windows on record: 214 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 107 up / 107 down (50% up)
- Typical move last 24h: ±0.275%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 02:15–02:30 | $1,388.40 | $1,388.08 | -0.023% | DOWN |
| 12-17 02:00–02:15 | $1,391.33 | $1,388.40 | -0.211% | DOWN |
| 12-17 01:45–02:00 | $1,393.89 | $1,391.33 | -0.184% | DOWN |
| 12-17 01:30–01:45 | $1,380.36 | $1,393.89 | +0.980% | UP |
| 12-17 01:15–01:30 | $1,377.62 | $1,380.36 | +0.199% | UP |
| 12-17 01:00–01:15 | $1,369.07 | $1,377.62 | +0.625% | UP |
| 12-17 00:45–01:00 | $1,371.29 | $1,369.07 | -0.162% | DOWN |
| 12-17 00:30–00:45 | $1,361.79 | $1,371.29 | +0.698% | UP |

Updated 2026-12-17 02:34 UTC. Data: `data/kalshi/windows15.csv`.
