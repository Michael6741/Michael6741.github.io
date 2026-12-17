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

- Windows on record: 218 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 101 up / 117 down (46% up)
- Typical move last 24h: ±0.279%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 03:15–03:30 | $44,886.36 | $44,801.53 | -0.189% | DOWN |
| 12-17 03:00–03:15 | $44,704.45 | $44,886.36 | +0.407% | UP |
| 12-17 02:45–03:00 | $44,873.48 | $44,704.45 | -0.377% | DOWN |
| 12-17 02:30–02:45 | $44,755.71 | $44,873.48 | +0.263% | UP |
| 12-17 02:15–02:30 | $44,823.93 | $44,755.71 | -0.152% | DOWN |
| 12-17 02:00–02:15 | $44,979.54 | $44,823.93 | -0.346% | DOWN |
| 12-17 01:45–02:00 | $45,220.12 | $44,979.54 | -0.532% | DOWN |
| 12-17 01:30–01:45 | $44,629.16 | $45,220.12 | +1.324% | UP |

## ETH

- Windows on record: 218 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 109 up / 109 down (50% up)
- Typical move last 24h: ±0.274%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 03:15–03:30 | $1,395.96 | $1,392.64 | -0.238% | DOWN |
| 12-17 03:00–03:15 | $1,390.37 | $1,395.96 | +0.402% | UP |
| 12-17 02:45–03:00 | $1,391.99 | $1,390.37 | -0.116% | DOWN |
| 12-17 02:30–02:45 | $1,388.08 | $1,391.99 | +0.282% | UP |
| 12-17 02:15–02:30 | $1,388.40 | $1,388.08 | -0.023% | DOWN |
| 12-17 02:00–02:15 | $1,391.33 | $1,388.40 | -0.211% | DOWN |
| 12-17 01:45–02:00 | $1,393.89 | $1,391.33 | -0.184% | DOWN |
| 12-17 01:30–01:45 | $1,380.36 | $1,393.89 | +0.980% | UP |

Updated 2026-12-17 03:33 UTC. Data: `data/kalshi/windows15.csv`.
