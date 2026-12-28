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

- Windows on record: 1286 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 10:15–10:30 | $48,263.01 | $48,244.16 | -0.039% | DOWN |
| 12-28 10:00–10:15 | $48,290.66 | $48,263.01 | -0.057% | DOWN |
| 12-28 09:45–10:00 | $48,275.78 | $48,290.66 | +0.031% | UP |
| 12-28 09:30–09:45 | $48,317.50 | $48,275.78 | -0.086% | DOWN |
| 12-28 09:15–09:30 | $48,137.35 | $48,317.50 | +0.374% | UP |
| 12-28 09:00–09:15 | $48,173.19 | $48,137.35 | -0.074% | DOWN |
| 12-28 08:45–09:00 | $48,133.66 | $48,173.19 | +0.082% | UP |
| 12-28 08:30–08:45 | $47,941.05 | $48,133.66 | +0.402% | UP |

## ETH

- Windows on record: 1286 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.192%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 10:15–10:30 | $1,533.23 | $1,534.72 | +0.097% | UP |
| 12-28 10:00–10:15 | $1,535.35 | $1,533.23 | -0.138% | DOWN |
| 12-28 09:45–10:00 | $1,534.81 | $1,535.35 | +0.035% | UP |
| 12-28 09:30–09:45 | $1,536.40 | $1,534.81 | -0.103% | DOWN |
| 12-28 09:15–09:30 | $1,531.99 | $1,536.40 | +0.288% | UP |
| 12-28 09:00–09:15 | $1,532.42 | $1,531.99 | -0.028% | DOWN |
| 12-28 08:45–09:00 | $1,534.45 | $1,532.42 | -0.132% | DOWN |
| 12-28 08:30–08:45 | $1,529.34 | $1,534.45 | +0.334% | UP |

Updated 2026-12-28 10:33 UTC. Data: `data/kalshi/windows15.csv`.
