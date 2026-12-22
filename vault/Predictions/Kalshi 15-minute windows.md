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

- Windows on record: 690 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 322 up / 350 down (48% up)
- Typical move last 24h: ±0.187%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 03:15–03:30 | $45,681.18 | $45,609.56 | -0.157% | DOWN |
| 12-22 03:00–03:15 | $45,417.63 | $45,681.18 | +0.580% | UP |
| 12-22 02:45–03:00 | $45,515.71 | $45,417.63 | -0.215% | DOWN |
| 12-22 02:30–02:45 | $45,287.93 | $45,515.71 | +0.503% | UP |
| 12-22 02:15–02:30 | $44,992.63 | $45,287.93 | +0.656% | UP |
| 12-22 02:00–02:15 | $44,989.06 | $44,992.63 | +0.008% | UP |
| 12-22 01:45–02:00 | $44,812.70 | $44,989.06 | +0.394% | UP |
| 12-22 01:30–01:45 | $44,826.50 | $44,812.70 | -0.031% | DOWN |

## ETH

- Windows on record: 690 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 03:15–03:30 | $1,511.38 | $1,505.39 | -0.396% | DOWN |
| 12-22 03:00–03:15 | $1,501.93 | $1,511.38 | +0.629% | UP |
| 12-22 02:45–03:00 | $1,504.47 | $1,501.93 | -0.169% | DOWN |
| 12-22 02:30–02:45 | $1,494.06 | $1,504.47 | +0.697% | UP |
| 12-22 02:15–02:30 | $1,485.34 | $1,494.06 | +0.587% | UP |
| 12-22 02:00–02:15 | $1,485.69 | $1,485.34 | -0.024% | DOWN |
| 12-22 01:45–02:00 | $1,478.37 | $1,485.69 | +0.495% | UP |
| 12-22 01:30–01:45 | $1,477.68 | $1,478.37 | +0.047% | UP |

Updated 2026-12-22 03:33 UTC. Data: `data/kalshi/windows15.csv`.
