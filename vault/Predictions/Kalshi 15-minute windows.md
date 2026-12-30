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

- Windows on record: 1478 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 10:15–10:30 | $48,643.01 | $48,616.27 | -0.055% | DOWN |
| 12-30 10:00–10:15 | $48,619.81 | $48,643.01 | +0.048% | UP |
| 12-30 09:45–10:00 | $48,633.11 | $48,619.81 | -0.027% | DOWN |
| 12-30 09:30–09:45 | $48,668.80 | $48,633.11 | -0.073% | DOWN |
| 12-30 09:15–09:30 | $48,678.13 | $48,668.80 | -0.019% | DOWN |
| 12-30 09:00–09:15 | $48,771.14 | $48,678.13 | -0.191% | DOWN |
| 12-30 08:45–09:00 | $48,679.63 | $48,771.14 | +0.188% | UP |
| 12-30 08:30–08:45 | $48,651.60 | $48,679.63 | +0.058% | UP |

## ETH

- Windows on record: 1478 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.181%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 10:15–10:30 | $1,573.98 | $1,573.62 | -0.023% | DOWN |
| 12-30 10:00–10:15 | $1,572.79 | $1,573.98 | +0.076% | UP |
| 12-30 09:45–10:00 | $1,573.87 | $1,572.79 | -0.069% | DOWN |
| 12-30 09:30–09:45 | $1,573.18 | $1,573.87 | +0.044% | UP |
| 12-30 09:15–09:30 | $1,571.95 | $1,573.18 | +0.078% | UP |
| 12-30 09:00–09:15 | $1,577.91 | $1,571.95 | -0.378% | DOWN |
| 12-30 08:45–09:00 | $1,574.99 | $1,577.91 | +0.185% | UP |
| 12-30 08:30–08:45 | $1,573.88 | $1,574.99 | +0.070% | UP |

Updated 2026-12-30 10:33 UTC. Data: `data/kalshi/windows15.csv`.
