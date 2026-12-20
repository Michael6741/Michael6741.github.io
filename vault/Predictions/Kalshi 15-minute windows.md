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

- Windows on record: 502 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 240 up / 262 down (48% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 04:15–04:30 | $46,407.17 | $46,393.57 | -0.029% | DOWN |
| 12-20 04:00–04:15 | $46,458.99 | $46,407.17 | -0.112% | DOWN |
| 12-20 03:45–04:00 | $46,378.40 | $46,458.99 | +0.174% | UP |
| 12-20 03:30–03:45 | $46,370.33 | $46,378.40 | +0.017% | UP |
| 12-20 03:15–03:30 | $46,310.56 | $46,370.33 | +0.129% | UP |
| 12-20 03:00–03:15 | $46,643.43 | $46,310.56 | -0.714% | DOWN |
| 12-20 02:45–03:00 | $46,681.18 | $46,643.43 | -0.081% | DOWN |
| 12-20 02:30–02:45 | $46,658.96 | $46,681.18 | +0.048% | UP |

## ETH

- Windows on record: 502 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 257 up / 245 down (51% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 04:15–04:30 | $1,545.13 | $1,545.37 | +0.015% | UP |
| 12-20 04:00–04:15 | $1,546.88 | $1,545.13 | -0.113% | DOWN |
| 12-20 03:45–04:00 | $1,544.93 | $1,546.88 | +0.126% | UP |
| 12-20 03:30–03:45 | $1,542.06 | $1,544.93 | +0.186% | UP |
| 12-20 03:15–03:30 | $1,539.65 | $1,542.06 | +0.157% | UP |
| 12-20 03:00–03:15 | $1,549.48 | $1,539.65 | -0.634% | DOWN |
| 12-20 02:45–03:00 | $1,550.67 | $1,549.48 | -0.077% | DOWN |
| 12-20 02:30–02:45 | $1,550.76 | $1,550.67 | -0.006% | DOWN |

Updated 2026-12-20 04:34 UTC. Data: `data/kalshi/windows15.csv`.
