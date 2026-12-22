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

- Windows on record: 743 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 329 up / 343 down (49% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 16:30–16:45 | $45,283.27 | $45,396.44 | +0.250% | UP |
| 12-22 16:15–16:30 | $45,230.12 | $45,283.27 | +0.117% | UP |
| 12-22 16:00–16:15 | $45,532.89 | $45,230.12 | -0.665% | DOWN |
| 12-22 15:45–16:00 | $45,532.76 | $45,532.89 | +0.000% | UP |
| 12-22 15:30–15:45 | $45,365.42 | $45,532.76 | +0.369% | UP |
| 12-22 15:15–15:30 | $45,438.83 | $45,365.42 | -0.162% | DOWN |
| 12-22 15:00–15:15 | $45,433.83 | $45,438.83 | +0.011% | UP |
| 12-22 14:45–15:00 | $45,333.64 | $45,433.83 | +0.221% | UP |

## ETH

- Windows on record: 743 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.244%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 16:30–16:45 | $1,469.70 | $1,472.05 | +0.160% | UP |
| 12-22 16:15–16:30 | $1,465.95 | $1,469.70 | +0.256% | UP |
| 12-22 16:00–16:15 | $1,475.24 | $1,465.95 | -0.630% | DOWN |
| 12-22 15:45–16:00 | $1,473.94 | $1,475.24 | +0.088% | UP |
| 12-22 15:30–15:45 | $1,467.79 | $1,473.94 | +0.419% | UP |
| 12-22 15:15–15:30 | $1,470.47 | $1,467.79 | -0.182% | DOWN |
| 12-22 15:00–15:15 | $1,472.75 | $1,470.47 | -0.155% | DOWN |
| 12-22 14:45–15:00 | $1,472.99 | $1,472.75 | -0.016% | DOWN |

Updated 2026-12-22 16:52 UTC. Data: `data/kalshi/windows15.csv`.
