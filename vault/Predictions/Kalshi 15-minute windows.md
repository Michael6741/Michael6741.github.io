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

- Windows on record: 126 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 58 up / 68 down (46% up)
- Typical move last 24h: ±0.290%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 04:15–04:30 | $44,945.94 | $44,993.81 | +0.106% | UP |
| 12-16 04:00–04:15 | $44,775.57 | $44,945.94 | +0.381% | UP |
| 12-16 03:45–04:00 | $44,726.17 | $44,775.57 | +0.110% | UP |
| 12-16 03:30–03:45 | $44,613.45 | $44,726.17 | +0.253% | UP |
| 12-16 03:15–03:30 | $44,762.88 | $44,613.45 | -0.334% | DOWN |
| 12-16 03:00–03:15 | $44,795.40 | $44,762.88 | -0.073% | DOWN |
| 12-16 02:45–03:00 | $44,783.20 | $44,795.40 | +0.027% | UP |
| 12-16 02:30–02:45 | $44,533.27 | $44,783.20 | +0.561% | UP |

## ETH

- Windows on record: 126 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 62 up / 64 down (49% up)
- Typical move last 24h: ±0.276%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 04:15–04:30 | $1,404.11 | $1,405.66 | +0.110% | UP |
| 12-16 04:00–04:15 | $1,400.99 | $1,404.11 | +0.223% | UP |
| 12-16 03:45–04:00 | $1,398.58 | $1,400.99 | +0.172% | UP |
| 12-16 03:30–03:45 | $1,396.44 | $1,398.58 | +0.153% | UP |
| 12-16 03:15–03:30 | $1,398.49 | $1,396.44 | -0.147% | DOWN |
| 12-16 03:00–03:15 | $1,397.15 | $1,398.49 | +0.096% | UP |
| 12-16 02:45–03:00 | $1,395.78 | $1,397.15 | +0.098% | UP |
| 12-16 02:30–02:45 | $1,384.81 | $1,395.78 | +0.792% | UP |

Updated 2026-12-16 04:39 UTC. Data: `data/kalshi/windows15.csv`.
