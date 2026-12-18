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

- Windows on record: 378 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 176 up / 202 down (47% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 21:15–21:30 | $45,503.52 | $45,504.03 | +0.001% | UP |
| 12-18 21:00–21:15 | $45,611.48 | $45,503.52 | -0.237% | DOWN |
| 12-18 20:45–21:00 | $45,495.25 | $45,611.48 | +0.256% | UP |
| 12-18 20:30–20:45 | $45,625.46 | $45,495.25 | -0.285% | DOWN |
| 12-18 20:15–20:30 | $45,610.09 | $45,625.46 | +0.034% | UP |
| 12-18 20:00–20:15 | $45,705.74 | $45,610.09 | -0.209% | DOWN |
| 12-18 19:45–20:00 | $45,661.54 | $45,705.74 | +0.097% | UP |
| 12-18 19:30–19:45 | $45,725.45 | $45,661.54 | -0.140% | DOWN |

## ETH

- Windows on record: 378 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 192 up / 186 down (51% up)
- Typical move last 24h: ±0.284%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 21:15–21:30 | $1,493.98 | $1,495.14 | +0.078% | UP |
| 12-18 21:00–21:15 | $1,496.59 | $1,493.98 | -0.174% | DOWN |
| 12-18 20:45–21:00 | $1,494.74 | $1,496.59 | +0.124% | UP |
| 12-18 20:30–20:45 | $1,498.07 | $1,494.74 | -0.222% | DOWN |
| 12-18 20:15–20:30 | $1,496.72 | $1,498.07 | +0.090% | UP |
| 12-18 20:00–20:15 | $1,497.61 | $1,496.72 | -0.059% | DOWN |
| 12-18 19:45–20:00 | $1,500.38 | $1,497.61 | -0.185% | DOWN |
| 12-18 19:30–19:45 | $1,497.74 | $1,500.38 | +0.176% | UP |

Updated 2026-12-18 21:34 UTC. Data: `data/kalshi/windows15.csv`.
