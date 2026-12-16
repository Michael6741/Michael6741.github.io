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

- Windows on record: 190 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 85 up / 105 down (45% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 20:15–20:30 | $43,710.98 | $43,749.95 | +0.089% | UP |
| 12-16 20:00–20:15 | $43,715.54 | $43,710.98 | -0.010% | DOWN |
| 12-16 19:45–20:00 | $43,574.08 | $43,715.54 | +0.325% | UP |
| 12-16 19:30–19:45 | $43,542.76 | $43,574.08 | +0.072% | UP |
| 12-16 19:15–19:30 | $43,545.10 | $43,542.76 | -0.005% | DOWN |
| 12-16 19:00–19:15 | $43,337.56 | $43,545.10 | +0.479% | UP |
| 12-16 18:45–19:00 | $42,943.42 | $43,337.56 | +0.918% | UP |
| 12-16 18:30–18:45 | $42,684.41 | $42,943.42 | +0.607% | UP |

## ETH

- Windows on record: 190 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 96 up / 94 down (51% up)
- Typical move last 24h: ±0.285%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 20:15–20:30 | $1,351.95 | $1,351.96 | +0.001% | UP |
| 12-16 20:00–20:15 | $1,350.02 | $1,351.95 | +0.143% | UP |
| 12-16 19:45–20:00 | $1,345.09 | $1,350.02 | +0.366% | UP |
| 12-16 19:30–19:45 | $1,344.25 | $1,345.09 | +0.062% | UP |
| 12-16 19:15–19:30 | $1,343.76 | $1,344.25 | +0.036% | UP |
| 12-16 19:00–19:15 | $1,340.59 | $1,343.76 | +0.236% | UP |
| 12-16 18:45–19:00 | $1,325.30 | $1,340.59 | +1.154% | UP |
| 12-16 18:30–18:45 | $1,320.96 | $1,325.30 | +0.329% | UP |

Updated 2026-12-16 20:34 UTC. Data: `data/kalshi/windows15.csv`.
