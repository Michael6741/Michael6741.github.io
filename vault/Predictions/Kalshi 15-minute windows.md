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

- Windows on record: 286 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 135 up / 151 down (47% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 22:15–22:30 | $45,785.79 | $45,591.00 | -0.425% | DOWN |
| 12-17 22:00–22:15 | $45,916.15 | $45,785.79 | -0.284% | DOWN |
| 12-17 21:45–22:00 | $45,837.35 | $45,916.15 | +0.172% | UP |
| 12-17 21:30–21:45 | $45,941.02 | $45,837.35 | -0.226% | DOWN |
| 12-17 21:15–21:30 | $45,990.85 | $45,941.02 | -0.108% | DOWN |
| 12-17 21:00–21:15 | $46,039.00 | $45,990.85 | -0.105% | DOWN |
| 12-17 20:45–21:00 | $46,079.12 | $46,039.00 | -0.087% | DOWN |
| 12-17 20:30–20:45 | $46,041.91 | $46,079.12 | +0.081% | UP |

## ETH

- Windows on record: 286 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 149 up / 137 down (52% up)
- Typical move last 24h: ±0.261%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 22:15–22:30 | $1,486.12 | $1,473.58 | -0.844% | DOWN |
| 12-17 22:00–22:15 | $1,489.00 | $1,486.12 | -0.193% | DOWN |
| 12-17 21:45–22:00 | $1,487.10 | $1,489.00 | +0.128% | UP |
| 12-17 21:30–21:45 | $1,489.52 | $1,487.10 | -0.163% | DOWN |
| 12-17 21:15–21:30 | $1,490.08 | $1,489.52 | -0.038% | DOWN |
| 12-17 21:00–21:15 | $1,488.14 | $1,490.08 | +0.130% | UP |
| 12-17 20:45–21:00 | $1,488.60 | $1,488.14 | -0.031% | DOWN |
| 12-17 20:30–20:45 | $1,489.63 | $1,488.60 | -0.069% | DOWN |

Updated 2026-12-17 22:35 UTC. Data: `data/kalshi/windows15.csv`.
