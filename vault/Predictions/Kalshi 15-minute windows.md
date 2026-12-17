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

- Windows on record: 290 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 136 up / 154 down (47% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 23:15–23:30 | $45,406.24 | $45,169.86 | -0.521% | DOWN |
| 12-17 23:00–23:15 | $45,660.74 | $45,406.24 | -0.557% | DOWN |
| 12-17 22:45–23:00 | $45,740.37 | $45,660.74 | -0.174% | DOWN |
| 12-17 22:30–22:45 | $45,591.00 | $45,740.37 | +0.328% | UP |
| 12-17 22:15–22:30 | $45,785.79 | $45,591.00 | -0.425% | DOWN |
| 12-17 22:00–22:15 | $45,916.15 | $45,785.79 | -0.284% | DOWN |
| 12-17 21:45–22:00 | $45,837.35 | $45,916.15 | +0.172% | UP |
| 12-17 21:30–21:45 | $45,941.02 | $45,837.35 | -0.226% | DOWN |

## ETH

- Windows on record: 290 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 150 up / 140 down (52% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 23:15–23:30 | $1,462.67 | $1,451.16 | -0.787% | DOWN |
| 12-17 23:00–23:15 | $1,472.00 | $1,462.67 | -0.634% | DOWN |
| 12-17 22:45–23:00 | $1,474.31 | $1,472.00 | -0.157% | DOWN |
| 12-17 22:30–22:45 | $1,473.58 | $1,474.31 | +0.050% | UP |
| 12-17 22:15–22:30 | $1,486.12 | $1,473.58 | -0.844% | DOWN |
| 12-17 22:00–22:15 | $1,489.00 | $1,486.12 | -0.193% | DOWN |
| 12-17 21:45–22:00 | $1,487.10 | $1,489.00 | +0.128% | UP |
| 12-17 21:30–21:45 | $1,489.52 | $1,487.10 | -0.163% | DOWN |

Updated 2026-12-17 23:34 UTC. Data: `data/kalshi/windows15.csv`.
