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

- Windows on record: 1231 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.130%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 20:30–20:45 | $50,231.15 | $49,938.80 | -0.582% | DOWN |
| 12-27 20:15–20:30 | $50,053.56 | $50,231.15 | +0.355% | UP |
| 12-27 20:00–20:15 | $50,173.36 | $50,053.56 | -0.239% | DOWN |
| 12-27 19:45–20:00 | $50,135.30 | $50,173.36 | +0.076% | UP |
| 12-27 19:30–19:45 | $50,199.94 | $50,135.30 | -0.129% | DOWN |
| 12-27 19:15–19:30 | $50,113.85 | $50,199.94 | +0.172% | UP |
| 12-27 19:00–19:15 | $50,164.99 | $50,113.85 | -0.102% | DOWN |
| 12-27 18:45–19:00 | $50,132.76 | $50,164.99 | +0.064% | UP |

## ETH

- Windows on record: 1231 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.142%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 20:30–20:45 | $1,607.32 | $1,598.26 | -0.564% | DOWN |
| 12-27 20:15–20:30 | $1,603.48 | $1,607.32 | +0.239% | UP |
| 12-27 20:00–20:15 | $1,606.60 | $1,603.48 | -0.194% | DOWN |
| 12-27 19:45–20:00 | $1,606.67 | $1,606.60 | -0.004% | DOWN |
| 12-27 19:30–19:45 | $1,608.95 | $1,606.67 | -0.142% | DOWN |
| 12-27 19:15–19:30 | $1,606.81 | $1,608.95 | +0.133% | UP |
| 12-27 19:00–19:15 | $1,606.65 | $1,606.81 | +0.010% | UP |
| 12-27 18:45–19:00 | $1,605.86 | $1,606.65 | +0.049% | UP |

Updated 2026-12-27 20:48 UTC. Data: `data/kalshi/windows15.csv`.
