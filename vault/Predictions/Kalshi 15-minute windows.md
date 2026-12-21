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

- Windows on record: 650 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 309 up / 341 down (48% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 17:15–17:30 | $45,023.61 | $44,977.10 | -0.103% | DOWN |
| 12-21 17:00–17:15 | $45,172.11 | $45,023.61 | -0.329% | DOWN |
| 12-21 16:45–17:00 | $45,154.44 | $45,172.11 | +0.039% | UP |
| 12-21 16:30–16:45 | $45,111.19 | $45,154.44 | +0.096% | UP |
| 12-21 16:15–16:30 | $45,145.04 | $45,111.19 | -0.075% | DOWN |
| 12-21 16:00–16:15 | $45,144.39 | $45,145.04 | +0.001% | UP |
| 12-21 15:45–16:00 | $45,080.47 | $45,144.39 | +0.142% | UP |
| 12-21 15:30–15:45 | $45,000.31 | $45,080.47 | +0.178% | UP |

## ETH

- Windows on record: 650 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 335 up / 315 down (52% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 17:15–17:30 | $1,477.53 | $1,478.06 | +0.036% | UP |
| 12-21 17:00–17:15 | $1,482.42 | $1,477.53 | -0.330% | DOWN |
| 12-21 16:45–17:00 | $1,478.98 | $1,482.42 | +0.233% | UP |
| 12-21 16:30–16:45 | $1,478.19 | $1,478.98 | +0.053% | UP |
| 12-21 16:15–16:30 | $1,477.93 | $1,478.19 | +0.018% | UP |
| 12-21 16:00–16:15 | $1,480.73 | $1,477.93 | -0.189% | DOWN |
| 12-21 15:45–16:00 | $1,476.80 | $1,480.73 | +0.266% | UP |
| 12-21 15:30–15:45 | $1,476.08 | $1,476.80 | +0.049% | UP |

Updated 2026-12-21 17:34 UTC. Data: `data/kalshi/windows15.csv`.
