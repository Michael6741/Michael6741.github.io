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

- Windows on record: 186 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 82 up / 104 down (44% up)
- Typical move last 24h: ±0.285%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 19:15–19:30 | $43,545.10 | $43,542.76 | -0.005% | DOWN |
| 12-16 19:00–19:15 | $43,337.56 | $43,545.10 | +0.479% | UP |
| 12-16 18:45–19:00 | $42,943.42 | $43,337.56 | +0.918% | UP |
| 12-16 18:30–18:45 | $42,684.41 | $42,943.42 | +0.607% | UP |
| 12-16 18:15–18:30 | $42,581.95 | $42,684.41 | +0.241% | UP |
| 12-16 18:00–18:15 | $42,675.56 | $42,581.95 | -0.219% | DOWN |
| 12-16 17:45–18:00 | $42,892.75 | $42,675.56 | -0.506% | DOWN |
| 12-16 17:30–17:45 | $42,891.56 | $42,892.75 | +0.003% | UP |

## ETH

- Windows on record: 186 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 92 up / 94 down (49% up)
- Typical move last 24h: ±0.286%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 19:15–19:30 | $1,343.76 | $1,344.25 | +0.036% | UP |
| 12-16 19:00–19:15 | $1,340.59 | $1,343.76 | +0.236% | UP |
| 12-16 18:45–19:00 | $1,325.30 | $1,340.59 | +1.154% | UP |
| 12-16 18:30–18:45 | $1,320.96 | $1,325.30 | +0.329% | UP |
| 12-16 18:15–18:30 | $1,315.09 | $1,320.96 | +0.446% | UP |
| 12-16 18:00–18:15 | $1,314.75 | $1,315.09 | +0.026% | UP |
| 12-16 17:45–18:00 | $1,317.21 | $1,314.75 | -0.187% | DOWN |
| 12-16 17:30–17:45 | $1,315.16 | $1,317.21 | +0.156% | UP |

Updated 2026-12-16 19:33 UTC. Data: `data/kalshi/windows15.csv`.
