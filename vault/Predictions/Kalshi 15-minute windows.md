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

- Windows on record: 1294 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.193%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 12:15–12:30 | $48,157.09 | $48,128.87 | -0.059% | DOWN |
| 12-28 12:00–12:15 | $48,110.93 | $48,157.09 | +0.096% | UP |
| 12-28 11:45–12:00 | $48,249.18 | $48,110.93 | -0.286% | DOWN |
| 12-28 11:30–11:45 | $48,283.79 | $48,249.18 | -0.072% | DOWN |
| 12-28 11:15–11:30 | $48,344.69 | $48,283.79 | -0.126% | DOWN |
| 12-28 11:00–11:15 | $48,160.97 | $48,344.69 | +0.382% | UP |
| 12-28 10:45–11:00 | $48,113.31 | $48,160.97 | +0.099% | UP |
| 12-28 10:30–10:45 | $48,244.16 | $48,113.31 | -0.271% | DOWN |

## ETH

- Windows on record: 1294 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 12:15–12:30 | $1,531.88 | $1,530.04 | -0.120% | DOWN |
| 12-28 12:00–12:15 | $1,527.79 | $1,531.88 | +0.268% | UP |
| 12-28 11:45–12:00 | $1,535.18 | $1,527.79 | -0.481% | DOWN |
| 12-28 11:30–11:45 | $1,535.98 | $1,535.18 | -0.052% | DOWN |
| 12-28 11:15–11:30 | $1,539.66 | $1,535.98 | -0.239% | DOWN |
| 12-28 11:00–11:15 | $1,533.39 | $1,539.66 | +0.409% | UP |
| 12-28 10:45–11:00 | $1,531.49 | $1,533.39 | +0.124% | UP |
| 12-28 10:30–10:45 | $1,534.72 | $1,531.49 | -0.210% | DOWN |

Updated 2026-12-28 12:34 UTC. Data: `data/kalshi/windows15.csv`.
