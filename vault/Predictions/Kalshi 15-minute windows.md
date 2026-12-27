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

- Windows on record: 1198 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.106%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 12:15–12:30 | $49,889.18 | $49,709.79 | -0.360% | DOWN |
| 12-27 12:00–12:15 | $49,988.63 | $49,889.18 | -0.199% | DOWN |
| 12-27 11:45–12:00 | $49,815.00 | $49,988.63 | +0.348% | UP |
| 12-27 11:30–11:45 | $49,715.85 | $49,815.00 | +0.199% | UP |
| 12-27 11:15–11:30 | $49,744.87 | $49,715.85 | -0.058% | DOWN |
| 12-27 11:00–11:15 | $49,759.23 | $49,744.87 | -0.029% | DOWN |
| 12-27 10:45–11:00 | $49,749.76 | $49,759.23 | +0.019% | UP |
| 12-27 10:30–10:45 | $49,788.55 | $49,749.76 | -0.078% | DOWN |

## ETH

- Windows on record: 1198 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.119%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 12:15–12:30 | $1,596.48 | $1,590.62 | -0.367% | DOWN |
| 12-27 12:00–12:15 | $1,597.08 | $1,596.48 | -0.038% | DOWN |
| 12-27 11:45–12:00 | $1,591.89 | $1,597.08 | +0.326% | UP |
| 12-27 11:30–11:45 | $1,590.48 | $1,591.89 | +0.089% | UP |
| 12-27 11:15–11:30 | $1,591.44 | $1,590.48 | -0.060% | DOWN |
| 12-27 11:00–11:15 | $1,591.39 | $1,591.44 | +0.003% | UP |
| 12-27 10:45–11:00 | $1,591.13 | $1,591.39 | +0.016% | UP |
| 12-27 10:30–10:45 | $1,593.30 | $1,591.13 | -0.136% | DOWN |

Updated 2026-12-27 12:33 UTC. Data: `data/kalshi/windows15.csv`.
