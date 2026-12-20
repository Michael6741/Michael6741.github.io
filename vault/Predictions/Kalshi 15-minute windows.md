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

- Windows on record: 509 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 244 up / 265 down (48% up)
- Typical move last 24h: ±0.138%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 06:00–06:15 | $46,444.80 | $46,624.17 | +0.386% | UP |
| 12-20 05:45–06:00 | $46,372.55 | $46,444.80 | +0.156% | UP |
| 12-20 05:30–05:45 | $46,308.37 | $46,372.55 | +0.139% | UP |
| 12-20 05:15–05:30 | $46,379.24 | $46,308.37 | -0.153% | DOWN |
| 12-20 05:00–05:15 | $46,356.07 | $46,379.24 | +0.050% | UP |
| 12-20 04:45–05:00 | $46,373.60 | $46,356.07 | -0.038% | DOWN |
| 12-20 04:30–04:45 | $46,393.57 | $46,373.60 | -0.043% | DOWN |
| 12-20 04:15–04:30 | $46,407.17 | $46,393.57 | -0.029% | DOWN |

## ETH

- Windows on record: 509 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 262 up / 247 down (51% up)
- Typical move last 24h: ±0.178%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 06:00–06:15 | $1,545.82 | $1,551.26 | +0.352% | UP |
| 12-20 05:45–06:00 | $1,542.95 | $1,545.82 | +0.186% | UP |
| 12-20 05:30–05:45 | $1,540.49 | $1,542.95 | +0.160% | UP |
| 12-20 05:15–05:30 | $1,544.23 | $1,540.49 | -0.242% | DOWN |
| 12-20 05:00–05:15 | $1,543.38 | $1,544.23 | +0.055% | UP |
| 12-20 04:45–05:00 | $1,545.85 | $1,543.38 | -0.160% | DOWN |
| 12-20 04:30–04:45 | $1,545.37 | $1,545.85 | +0.031% | UP |
| 12-20 04:15–04:30 | $1,545.13 | $1,545.37 | +0.015% | UP |

Updated 2026-12-20 06:28 UTC. Data: `data/kalshi/windows15.csv`.
