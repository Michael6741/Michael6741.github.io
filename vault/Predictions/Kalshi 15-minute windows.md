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

- Windows on record: 570 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 273 up / 297 down (48% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 21:15–21:30 | $46,642.48 | $46,617.54 | -0.053% | DOWN |
| 12-20 21:00–21:15 | $46,570.94 | $46,642.48 | +0.154% | UP |
| 12-20 20:45–21:00 | $46,729.04 | $46,570.94 | -0.338% | DOWN |
| 12-20 20:30–20:45 | $46,796.27 | $46,729.04 | -0.144% | DOWN |
| 12-20 20:15–20:30 | $46,850.80 | $46,796.27 | -0.116% | DOWN |
| 12-20 20:00–20:15 | $46,842.02 | $46,850.80 | +0.019% | UP |
| 12-20 19:45–20:00 | $46,863.31 | $46,842.02 | -0.045% | DOWN |
| 12-20 19:30–19:45 | $46,827.58 | $46,863.31 | +0.076% | UP |

## ETH

- Windows on record: 570 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 296 up / 274 down (52% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 21:15–21:30 | $1,547.34 | $1,548.36 | +0.066% | UP |
| 12-20 21:00–21:15 | $1,544.39 | $1,547.34 | +0.191% | UP |
| 12-20 20:45–21:00 | $1,549.45 | $1,544.39 | -0.327% | DOWN |
| 12-20 20:30–20:45 | $1,551.87 | $1,549.45 | -0.156% | DOWN |
| 12-20 20:15–20:30 | $1,553.79 | $1,551.87 | -0.124% | DOWN |
| 12-20 20:00–20:15 | $1,554.09 | $1,553.79 | -0.019% | DOWN |
| 12-20 19:45–20:00 | $1,552.75 | $1,554.09 | +0.086% | UP |
| 12-20 19:30–19:45 | $1,551.24 | $1,552.75 | +0.097% | UP |

Updated 2026-12-20 21:33 UTC. Data: `data/kalshi/windows15.csv`.
