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

- Windows on record: 506 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 241 up / 265 down (48% up)
- Typical move last 24h: ±0.135%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 05:15–05:30 | $46,379.24 | $46,308.37 | -0.153% | DOWN |
| 12-20 05:00–05:15 | $46,356.07 | $46,379.24 | +0.050% | UP |
| 12-20 04:45–05:00 | $46,373.60 | $46,356.07 | -0.038% | DOWN |
| 12-20 04:30–04:45 | $46,393.57 | $46,373.60 | -0.043% | DOWN |
| 12-20 04:15–04:30 | $46,407.17 | $46,393.57 | -0.029% | DOWN |
| 12-20 04:00–04:15 | $46,458.99 | $46,407.17 | -0.112% | DOWN |
| 12-20 03:45–04:00 | $46,378.40 | $46,458.99 | +0.174% | UP |
| 12-20 03:30–03:45 | $46,370.33 | $46,378.40 | +0.017% | UP |

## ETH

- Windows on record: 506 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 259 up / 247 down (51% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 05:15–05:30 | $1,544.23 | $1,540.49 | -0.242% | DOWN |
| 12-20 05:00–05:15 | $1,543.38 | $1,544.23 | +0.055% | UP |
| 12-20 04:45–05:00 | $1,545.85 | $1,543.38 | -0.160% | DOWN |
| 12-20 04:30–04:45 | $1,545.37 | $1,545.85 | +0.031% | UP |
| 12-20 04:15–04:30 | $1,545.13 | $1,545.37 | +0.015% | UP |
| 12-20 04:00–04:15 | $1,546.88 | $1,545.13 | -0.113% | DOWN |
| 12-20 03:45–04:00 | $1,544.93 | $1,546.88 | +0.126% | UP |
| 12-20 03:30–03:45 | $1,542.06 | $1,544.93 | +0.186% | UP |

Updated 2026-12-20 05:34 UTC. Data: `data/kalshi/windows15.csv`.
