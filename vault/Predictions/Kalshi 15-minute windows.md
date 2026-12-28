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

- Windows on record: 1290 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.199%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 11:15–11:30 | $48,344.69 | $48,283.79 | -0.126% | DOWN |
| 12-28 11:00–11:15 | $48,160.97 | $48,344.69 | +0.382% | UP |
| 12-28 10:45–11:00 | $48,113.31 | $48,160.97 | +0.099% | UP |
| 12-28 10:30–10:45 | $48,244.16 | $48,113.31 | -0.271% | DOWN |
| 12-28 10:15–10:30 | $48,263.01 | $48,244.16 | -0.039% | DOWN |
| 12-28 10:00–10:15 | $48,290.66 | $48,263.01 | -0.057% | DOWN |
| 12-28 09:45–10:00 | $48,275.78 | $48,290.66 | +0.031% | UP |
| 12-28 09:30–09:45 | $48,317.50 | $48,275.78 | -0.086% | DOWN |

## ETH

- Windows on record: 1290 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 11:15–11:30 | $1,539.66 | $1,535.98 | -0.239% | DOWN |
| 12-28 11:00–11:15 | $1,533.39 | $1,539.66 | +0.409% | UP |
| 12-28 10:45–11:00 | $1,531.49 | $1,533.39 | +0.124% | UP |
| 12-28 10:30–10:45 | $1,534.72 | $1,531.49 | -0.210% | DOWN |
| 12-28 10:15–10:30 | $1,533.23 | $1,534.72 | +0.097% | UP |
| 12-28 10:00–10:15 | $1,535.35 | $1,533.23 | -0.138% | DOWN |
| 12-28 09:45–10:00 | $1,534.81 | $1,535.35 | +0.035% | UP |
| 12-28 09:30–09:45 | $1,536.40 | $1,534.81 | -0.103% | DOWN |

Updated 2026-12-28 11:33 UTC. Data: `data/kalshi/windows15.csv`.
