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

- Windows on record: 374 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 174 up / 200 down (47% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 20:15–20:30 | $45,610.09 | $45,625.46 | +0.034% | UP |
| 12-18 20:00–20:15 | $45,705.74 | $45,610.09 | -0.209% | DOWN |
| 12-18 19:45–20:00 | $45,661.54 | $45,705.74 | +0.097% | UP |
| 12-18 19:30–19:45 | $45,725.45 | $45,661.54 | -0.140% | DOWN |
| 12-18 19:15–19:30 | $45,743.11 | $45,725.45 | -0.039% | DOWN |
| 12-18 19:00–19:15 | $45,736.76 | $45,743.11 | +0.014% | UP |
| 12-18 18:45–19:00 | $45,865.30 | $45,736.76 | -0.280% | DOWN |
| 12-18 18:30–18:45 | $45,832.08 | $45,865.30 | +0.072% | UP |

## ETH

- Windows on record: 374 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 190 up / 184 down (51% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 20:15–20:30 | $1,496.72 | $1,498.07 | +0.090% | UP |
| 12-18 20:00–20:15 | $1,497.61 | $1,496.72 | -0.059% | DOWN |
| 12-18 19:45–20:00 | $1,500.38 | $1,497.61 | -0.185% | DOWN |
| 12-18 19:30–19:45 | $1,497.74 | $1,500.38 | +0.176% | UP |
| 12-18 19:15–19:30 | $1,498.63 | $1,497.74 | -0.059% | DOWN |
| 12-18 19:00–19:15 | $1,499.60 | $1,498.63 | -0.065% | DOWN |
| 12-18 18:45–19:00 | $1,505.26 | $1,499.60 | -0.376% | DOWN |
| 12-18 18:30–18:45 | $1,502.77 | $1,505.26 | +0.166% | UP |

Updated 2026-12-18 20:33 UTC. Data: `data/kalshi/windows15.csv`.
