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

- Windows on record: 281 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 134 up / 147 down (48% up)
- Typical move last 24h: ±0.244%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 21:00–21:15 | $46,039.00 | $45,990.85 | -0.105% | DOWN |
| 12-17 20:45–21:00 | $46,079.12 | $46,039.00 | -0.087% | DOWN |
| 12-17 20:30–20:45 | $46,041.91 | $46,079.12 | +0.081% | UP |
| 12-17 20:15–20:30 | $45,828.48 | $46,041.91 | +0.466% | UP |
| 12-17 20:00–20:15 | $45,847.36 | $45,828.48 | -0.041% | DOWN |
| 12-17 19:45–20:00 | $45,919.16 | $45,847.36 | -0.156% | DOWN |
| 12-17 19:30–19:45 | $45,881.19 | $45,919.16 | +0.083% | UP |
| 12-17 19:15–19:30 | $46,133.34 | $45,881.19 | -0.547% | DOWN |

## ETH

- Windows on record: 281 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 57 up (YES) / 39 down (NO)
- Last 7 days: 148 up / 133 down (53% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 21:00–21:15 | $1,488.14 | $1,490.08 | +0.130% | UP |
| 12-17 20:45–21:00 | $1,488.60 | $1,488.14 | -0.031% | DOWN |
| 12-17 20:30–20:45 | $1,489.63 | $1,488.60 | -0.069% | DOWN |
| 12-17 20:15–20:30 | $1,490.35 | $1,489.63 | -0.048% | DOWN |
| 12-17 20:00–20:15 | $1,487.43 | $1,490.35 | +0.196% | UP |
| 12-17 19:45–20:00 | $1,488.01 | $1,487.43 | -0.039% | DOWN |
| 12-17 19:30–19:45 | $1,483.30 | $1,488.01 | +0.318% | UP |
| 12-17 19:15–19:30 | $1,487.93 | $1,483.30 | -0.311% | DOWN |

Updated 2026-12-17 21:17 UTC. Data: `data/kalshi/windows15.csv`.
