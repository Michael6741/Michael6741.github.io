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

- Windows on record: 1006 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 57 up (YES) / 39 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 12:15–12:30 | $50,293.01 | $50,347.20 | +0.108% | UP |
| 12-25 12:00–12:15 | $50,317.22 | $50,293.01 | -0.048% | DOWN |
| 12-25 11:45–12:00 | $50,303.67 | $50,317.22 | +0.027% | UP |
| 12-25 11:30–11:45 | $50,184.43 | $50,303.67 | +0.238% | UP |
| 12-25 11:15–11:30 | $50,108.57 | $50,184.43 | +0.151% | UP |
| 12-25 11:00–11:15 | $50,409.22 | $50,108.57 | -0.596% | DOWN |
| 12-25 10:45–11:00 | $50,542.88 | $50,409.22 | -0.264% | DOWN |
| 12-25 10:30–10:45 | $50,473.55 | $50,542.88 | +0.137% | UP |

## ETH

- Windows on record: 1006 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 362 up / 310 down (54% up)
- Typical move last 24h: ±0.243%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 12:15–12:30 | $1,611.32 | $1,612.04 | +0.045% | UP |
| 12-25 12:00–12:15 | $1,608.99 | $1,611.32 | +0.145% | UP |
| 12-25 11:45–12:00 | $1,607.38 | $1,608.99 | +0.100% | UP |
| 12-25 11:30–11:45 | $1,604.52 | $1,607.38 | +0.178% | UP |
| 12-25 11:15–11:30 | $1,605.53 | $1,604.52 | -0.063% | DOWN |
| 12-25 11:00–11:15 | $1,611.01 | $1,605.53 | -0.340% | DOWN |
| 12-25 10:45–11:00 | $1,617.38 | $1,611.01 | -0.394% | DOWN |
| 12-25 10:30–10:45 | $1,607.32 | $1,617.38 | +0.626% | UP |

Updated 2026-12-25 12:33 UTC. Data: `data/kalshi/windows15.csv`.
