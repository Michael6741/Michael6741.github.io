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

- Windows on record: 562 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 270 up / 292 down (48% up)
- Typical move last 24h: ±0.157%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 19:15–19:30 | $46,826.92 | $46,827.58 | +0.001% | UP |
| 12-20 19:00–19:15 | $46,830.59 | $46,826.92 | -0.008% | DOWN |
| 12-20 18:45–19:00 | $46,712.19 | $46,830.59 | +0.254% | UP |
| 12-20 18:30–18:45 | $46,713.81 | $46,712.19 | -0.004% | DOWN |
| 12-20 18:15–18:30 | $46,741.91 | $46,713.81 | -0.060% | DOWN |
| 12-20 18:00–18:15 | $46,679.35 | $46,741.91 | +0.134% | UP |
| 12-20 17:45–18:00 | $46,781.22 | $46,679.35 | -0.218% | DOWN |
| 12-20 17:30–17:45 | $46,794.71 | $46,781.22 | -0.029% | DOWN |

## ETH

- Windows on record: 562 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 292 up / 270 down (52% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 19:15–19:30 | $1,551.09 | $1,551.24 | +0.010% | UP |
| 12-20 19:00–19:15 | $1,551.38 | $1,551.09 | -0.019% | DOWN |
| 12-20 18:45–19:00 | $1,544.59 | $1,551.38 | +0.440% | UP |
| 12-20 18:30–18:45 | $1,543.33 | $1,544.59 | +0.082% | UP |
| 12-20 18:15–18:30 | $1,543.92 | $1,543.33 | -0.038% | DOWN |
| 12-20 18:00–18:15 | $1,546.91 | $1,543.92 | -0.193% | DOWN |
| 12-20 17:45–18:00 | $1,549.59 | $1,546.91 | -0.173% | DOWN |
| 12-20 17:30–17:45 | $1,549.34 | $1,549.59 | +0.016% | UP |

Updated 2026-12-20 19:33 UTC. Data: `data/kalshi/windows15.csv`.
