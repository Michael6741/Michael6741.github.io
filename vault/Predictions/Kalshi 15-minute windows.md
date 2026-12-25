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

- Windows on record: 1042 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.219%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 21:15–21:30 | $49,431.50 | $49,677.91 | +0.498% | UP |
| 12-25 21:00–21:15 | $49,358.30 | $49,431.50 | +0.148% | UP |
| 12-25 20:45–21:00 | $49,368.57 | $49,358.30 | -0.021% | DOWN |
| 12-25 20:30–20:45 | $49,324.81 | $49,368.57 | +0.089% | UP |
| 12-25 20:15–20:30 | $49,327.90 | $49,324.81 | -0.006% | DOWN |
| 12-25 20:00–20:15 | $49,426.04 | $49,327.90 | -0.199% | DOWN |
| 12-25 19:45–20:00 | $49,421.65 | $49,426.04 | +0.009% | UP |
| 12-25 19:30–19:45 | $49,374.39 | $49,421.65 | +0.096% | UP |

## ETH

- Windows on record: 1042 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.218%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 21:15–21:30 | $1,573.37 | $1,583.70 | +0.657% | UP |
| 12-25 21:00–21:15 | $1,572.32 | $1,573.37 | +0.067% | UP |
| 12-25 20:45–21:00 | $1,574.23 | $1,572.32 | -0.121% | DOWN |
| 12-25 20:30–20:45 | $1,573.64 | $1,574.23 | +0.037% | UP |
| 12-25 20:15–20:30 | $1,573.54 | $1,573.64 | +0.006% | UP |
| 12-25 20:00–20:15 | $1,575.71 | $1,573.54 | -0.138% | DOWN |
| 12-25 19:45–20:00 | $1,575.51 | $1,575.71 | +0.013% | UP |
| 12-25 19:30–19:45 | $1,574.37 | $1,575.51 | +0.072% | UP |

Updated 2026-12-25 21:33 UTC. Data: `data/kalshi/windows15.csv`.
