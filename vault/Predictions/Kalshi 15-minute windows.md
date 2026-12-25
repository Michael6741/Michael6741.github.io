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

- Windows on record: 1046 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.211%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 22:15–22:30 | $50,066.85 | $49,825.83 | -0.481% | DOWN |
| 12-25 22:00–22:15 | $49,785.41 | $50,066.85 | +0.565% | UP |
| 12-25 21:45–22:00 | $49,770.63 | $49,785.41 | +0.030% | UP |
| 12-25 21:30–21:45 | $49,677.91 | $49,770.63 | +0.187% | UP |
| 12-25 21:15–21:30 | $49,431.50 | $49,677.91 | +0.498% | UP |
| 12-25 21:00–21:15 | $49,358.30 | $49,431.50 | +0.148% | UP |
| 12-25 20:45–21:00 | $49,368.57 | $49,358.30 | -0.021% | DOWN |
| 12-25 20:30–20:45 | $49,324.81 | $49,368.57 | +0.089% | UP |

## ETH

- Windows on record: 1046 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.224%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 22:15–22:30 | $1,599.59 | $1,589.33 | -0.641% | DOWN |
| 12-25 22:00–22:15 | $1,586.03 | $1,599.59 | +0.855% | UP |
| 12-25 21:45–22:00 | $1,587.35 | $1,586.03 | -0.083% | DOWN |
| 12-25 21:30–21:45 | $1,583.70 | $1,587.35 | +0.231% | UP |
| 12-25 21:15–21:30 | $1,573.37 | $1,583.70 | +0.657% | UP |
| 12-25 21:00–21:15 | $1,572.32 | $1,573.37 | +0.067% | UP |
| 12-25 20:45–21:00 | $1,574.23 | $1,572.32 | -0.121% | DOWN |
| 12-25 20:30–20:45 | $1,573.64 | $1,574.23 | +0.037% | UP |

Updated 2026-12-25 22:33 UTC. Data: `data/kalshi/windows15.csv`.
