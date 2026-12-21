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

- Windows on record: 594 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 284 up / 310 down (48% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 03:15–03:30 | $45,722.34 | $45,691.14 | -0.068% | DOWN |
| 12-21 03:00–03:15 | $45,600.81 | $45,722.34 | +0.267% | UP |
| 12-21 02:45–03:00 | $45,810.52 | $45,600.81 | -0.458% | DOWN |
| 12-21 02:30–02:45 | $45,998.44 | $45,810.52 | -0.408% | DOWN |
| 12-21 02:15–02:30 | $46,085.60 | $45,998.44 | -0.189% | DOWN |
| 12-21 02:00–02:15 | $46,066.24 | $46,085.60 | +0.042% | UP |
| 12-21 01:45–02:00 | $45,931.71 | $46,066.24 | +0.293% | UP |
| 12-21 01:30–01:45 | $45,914.83 | $45,931.71 | +0.037% | UP |

## ETH

- Windows on record: 594 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 306 up / 288 down (52% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 03:15–03:30 | $1,506.38 | $1,506.50 | +0.008% | UP |
| 12-21 03:00–03:15 | $1,496.92 | $1,506.38 | +0.632% | UP |
| 12-21 02:45–03:00 | $1,504.62 | $1,496.92 | -0.512% | DOWN |
| 12-21 02:30–02:45 | $1,512.40 | $1,504.62 | -0.514% | DOWN |
| 12-21 02:15–02:30 | $1,516.16 | $1,512.40 | -0.248% | DOWN |
| 12-21 02:00–02:15 | $1,518.61 | $1,516.16 | -0.161% | DOWN |
| 12-21 01:45–02:00 | $1,516.02 | $1,518.61 | +0.171% | UP |
| 12-21 01:30–01:45 | $1,516.49 | $1,516.02 | -0.031% | DOWN |

Updated 2026-12-21 03:33 UTC. Data: `data/kalshi/windows15.csv`.
