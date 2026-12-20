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

- Windows on record: 566 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 272 up / 294 down (48% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 20:15–20:30 | $46,850.80 | $46,796.27 | -0.116% | DOWN |
| 12-20 20:00–20:15 | $46,842.02 | $46,850.80 | +0.019% | UP |
| 12-20 19:45–20:00 | $46,863.31 | $46,842.02 | -0.045% | DOWN |
| 12-20 19:30–19:45 | $46,827.58 | $46,863.31 | +0.076% | UP |
| 12-20 19:15–19:30 | $46,826.92 | $46,827.58 | +0.001% | UP |
| 12-20 19:00–19:15 | $46,830.59 | $46,826.92 | -0.008% | DOWN |
| 12-20 18:45–19:00 | $46,712.19 | $46,830.59 | +0.254% | UP |
| 12-20 18:30–18:45 | $46,713.81 | $46,712.19 | -0.004% | DOWN |

## ETH

- Windows on record: 566 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 294 up / 272 down (52% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 20:15–20:30 | $1,553.79 | $1,551.87 | -0.124% | DOWN |
| 12-20 20:00–20:15 | $1,554.09 | $1,553.79 | -0.019% | DOWN |
| 12-20 19:45–20:00 | $1,552.75 | $1,554.09 | +0.086% | UP |
| 12-20 19:30–19:45 | $1,551.24 | $1,552.75 | +0.097% | UP |
| 12-20 19:15–19:30 | $1,551.09 | $1,551.24 | +0.010% | UP |
| 12-20 19:00–19:15 | $1,551.38 | $1,551.09 | -0.019% | DOWN |
| 12-20 18:45–19:00 | $1,544.59 | $1,551.38 | +0.440% | UP |
| 12-20 18:30–18:45 | $1,543.33 | $1,544.59 | +0.082% | UP |

Updated 2026-12-20 20:33 UTC. Data: `data/kalshi/windows15.csv`.
