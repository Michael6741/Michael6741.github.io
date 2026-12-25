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

- Windows on record: 1038 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.217%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 20:15–20:30 | $49,327.90 | $49,324.81 | -0.006% | DOWN |
| 12-25 20:00–20:15 | $49,426.04 | $49,327.90 | -0.199% | DOWN |
| 12-25 19:45–20:00 | $49,421.65 | $49,426.04 | +0.009% | UP |
| 12-25 19:30–19:45 | $49,374.39 | $49,421.65 | +0.096% | UP |
| 12-25 19:15–19:30 | $49,361.42 | $49,374.39 | +0.026% | UP |
| 12-25 19:00–19:15 | $49,453.21 | $49,361.42 | -0.186% | DOWN |
| 12-25 18:45–19:00 | $49,450.23 | $49,453.21 | +0.006% | UP |
| 12-25 18:30–18:45 | $49,447.76 | $49,450.23 | +0.005% | UP |

## ETH

- Windows on record: 1038 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 20:15–20:30 | $1,573.54 | $1,573.64 | +0.006% | UP |
| 12-25 20:00–20:15 | $1,575.71 | $1,573.54 | -0.138% | DOWN |
| 12-25 19:45–20:00 | $1,575.51 | $1,575.71 | +0.013% | UP |
| 12-25 19:30–19:45 | $1,574.37 | $1,575.51 | +0.072% | UP |
| 12-25 19:15–19:30 | $1,571.90 | $1,574.37 | +0.157% | UP |
| 12-25 19:00–19:15 | $1,575.34 | $1,571.90 | -0.218% | DOWN |
| 12-25 18:45–19:00 | $1,575.54 | $1,575.34 | -0.013% | DOWN |
| 12-25 18:30–18:45 | $1,575.29 | $1,575.54 | +0.016% | UP |

Updated 2026-12-25 20:33 UTC. Data: `data/kalshi/windows15.csv`.
