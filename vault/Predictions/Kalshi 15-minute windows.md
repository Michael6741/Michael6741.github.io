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

- Windows on record: 1138 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.153%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 21:15–21:30 | $49,364.80 | $49,169.34 | -0.396% | DOWN |
| 12-26 21:00–21:15 | $49,393.77 | $49,364.80 | -0.059% | DOWN |
| 12-26 20:45–21:00 | $49,404.70 | $49,393.77 | -0.022% | DOWN |
| 12-26 20:30–20:45 | $49,372.53 | $49,404.70 | +0.065% | UP |
| 12-26 20:15–20:30 | $49,338.22 | $49,372.53 | +0.070% | UP |
| 12-26 20:00–20:15 | $49,460.62 | $49,338.22 | -0.247% | DOWN |
| 12-26 19:45–20:00 | $49,406.66 | $49,460.62 | +0.109% | UP |
| 12-26 19:30–19:45 | $49,427.25 | $49,406.66 | -0.042% | DOWN |

## ETH

- Windows on record: 1138 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 21:15–21:30 | $1,575.92 | $1,568.56 | -0.467% | DOWN |
| 12-26 21:00–21:15 | $1,578.47 | $1,575.92 | -0.162% | DOWN |
| 12-26 20:45–21:00 | $1,578.97 | $1,578.47 | -0.032% | DOWN |
| 12-26 20:30–20:45 | $1,576.08 | $1,578.97 | +0.183% | UP |
| 12-26 20:15–20:30 | $1,574.95 | $1,576.08 | +0.072% | UP |
| 12-26 20:00–20:15 | $1,579.87 | $1,574.95 | -0.311% | DOWN |
| 12-26 19:45–20:00 | $1,577.64 | $1,579.87 | +0.141% | UP |
| 12-26 19:30–19:45 | $1,578.63 | $1,577.64 | -0.063% | DOWN |

Updated 2026-12-26 21:33 UTC. Data: `data/kalshi/windows15.csv`.
