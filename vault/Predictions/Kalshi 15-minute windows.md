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

- Windows on record: 550 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 263 up / 287 down (48% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 16:15–16:30 | $46,493.53 | $46,485.14 | -0.018% | DOWN |
| 12-20 16:00–16:15 | $46,345.80 | $46,493.53 | +0.319% | UP |
| 12-20 15:45–16:00 | $46,309.97 | $46,345.80 | +0.077% | UP |
| 12-20 15:30–15:45 | $46,314.12 | $46,309.97 | -0.009% | DOWN |
| 12-20 15:15–15:30 | $46,186.02 | $46,314.12 | +0.277% | UP |
| 12-20 15:00–15:15 | $46,144.98 | $46,186.02 | +0.089% | UP |
| 12-20 14:45–15:00 | $46,247.87 | $46,144.98 | -0.223% | DOWN |
| 12-20 14:30–14:45 | $46,447.68 | $46,247.87 | -0.430% | DOWN |

## ETH

- Windows on record: 550 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 284 up / 266 down (52% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 16:15–16:30 | $1,536.49 | $1,538.49 | +0.130% | UP |
| 12-20 16:00–16:15 | $1,532.46 | $1,536.49 | +0.263% | UP |
| 12-20 15:45–16:00 | $1,529.75 | $1,532.46 | +0.177% | UP |
| 12-20 15:30–15:45 | $1,529.29 | $1,529.75 | +0.030% | UP |
| 12-20 15:15–15:30 | $1,525.09 | $1,529.29 | +0.275% | UP |
| 12-20 15:00–15:15 | $1,523.75 | $1,525.09 | +0.088% | UP |
| 12-20 14:45–15:00 | $1,528.76 | $1,523.75 | -0.328% | DOWN |
| 12-20 14:30–14:45 | $1,538.02 | $1,528.76 | -0.602% | DOWN |

Updated 2026-12-20 16:33 UTC. Data: `data/kalshi/windows15.csv`.
