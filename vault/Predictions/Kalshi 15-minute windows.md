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

- Windows on record: 130 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 60 up / 70 down (46% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 05:15–05:30 | $44,986.01 | $44,916.36 | -0.155% | DOWN |
| 12-16 05:00–05:15 | $44,976.18 | $44,986.01 | +0.022% | UP |
| 12-16 04:45–05:00 | $44,885.99 | $44,976.18 | +0.201% | UP |
| 12-16 04:30–04:45 | $44,993.81 | $44,885.99 | -0.240% | DOWN |
| 12-16 04:15–04:30 | $44,945.94 | $44,993.81 | +0.106% | UP |
| 12-16 04:00–04:15 | $44,775.57 | $44,945.94 | +0.381% | UP |
| 12-16 03:45–04:00 | $44,726.17 | $44,775.57 | +0.110% | UP |
| 12-16 03:30–03:45 | $44,613.45 | $44,726.17 | +0.253% | UP |

## ETH

- Windows on record: 130 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 64 up / 66 down (49% up)
- Typical move last 24h: ±0.272%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 05:15–05:30 | $1,407.03 | $1,407.52 | +0.035% | UP |
| 12-16 05:00–05:15 | $1,407.73 | $1,407.03 | -0.050% | DOWN |
| 12-16 04:45–05:00 | $1,403.96 | $1,407.73 | +0.269% | UP |
| 12-16 04:30–04:45 | $1,405.66 | $1,403.96 | -0.121% | DOWN |
| 12-16 04:15–04:30 | $1,404.11 | $1,405.66 | +0.110% | UP |
| 12-16 04:00–04:15 | $1,400.99 | $1,404.11 | +0.223% | UP |
| 12-16 03:45–04:00 | $1,398.58 | $1,400.99 | +0.172% | UP |
| 12-16 03:30–03:45 | $1,396.44 | $1,398.58 | +0.153% | UP |

Updated 2026-12-16 05:33 UTC. Data: `data/kalshi/windows15.csv`.
