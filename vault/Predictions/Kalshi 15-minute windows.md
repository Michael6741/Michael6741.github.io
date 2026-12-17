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

- Windows on record: 222 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 103 up / 119 down (46% up)
- Typical move last 24h: ±0.282%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 04:15–04:30 | $44,886.09 | $44,998.16 | +0.250% | UP |
| 12-17 04:00–04:15 | $45,042.16 | $44,886.09 | -0.346% | DOWN |
| 12-17 03:45–04:00 | $45,045.03 | $45,042.16 | -0.006% | DOWN |
| 12-17 03:30–03:45 | $44,801.53 | $45,045.03 | +0.543% | UP |
| 12-17 03:15–03:30 | $44,886.36 | $44,801.53 | -0.189% | DOWN |
| 12-17 03:00–03:15 | $44,704.45 | $44,886.36 | +0.407% | UP |
| 12-17 02:45–03:00 | $44,873.48 | $44,704.45 | -0.377% | DOWN |
| 12-17 02:30–02:45 | $44,755.71 | $44,873.48 | +0.263% | UP |

## ETH

- Windows on record: 222 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 111 up / 111 down (50% up)
- Typical move last 24h: ±0.277%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 04:15–04:30 | $1,392.06 | $1,396.09 | +0.289% | UP |
| 12-17 04:00–04:15 | $1,395.56 | $1,392.06 | -0.251% | DOWN |
| 12-17 03:45–04:00 | $1,396.84 | $1,395.56 | -0.092% | DOWN |
| 12-17 03:30–03:45 | $1,392.64 | $1,396.84 | +0.302% | UP |
| 12-17 03:15–03:30 | $1,395.96 | $1,392.64 | -0.238% | DOWN |
| 12-17 03:00–03:15 | $1,390.37 | $1,395.96 | +0.402% | UP |
| 12-17 02:45–03:00 | $1,391.99 | $1,390.37 | -0.116% | DOWN |
| 12-17 02:30–02:45 | $1,388.08 | $1,391.99 | +0.282% | UP |

Updated 2026-12-17 04:33 UTC. Data: `data/kalshi/windows15.csv`.
