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

- Windows on record: 1034 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.221%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 19:15–19:30 | $49,361.42 | $49,374.39 | +0.026% | UP |
| 12-25 19:00–19:15 | $49,453.21 | $49,361.42 | -0.186% | DOWN |
| 12-25 18:45–19:00 | $49,450.23 | $49,453.21 | +0.006% | UP |
| 12-25 18:30–18:45 | $49,447.76 | $49,450.23 | +0.005% | UP |
| 12-25 18:15–18:30 | $49,346.81 | $49,447.76 | +0.205% | UP |
| 12-25 18:00–18:15 | $49,365.76 | $49,346.81 | -0.038% | DOWN |
| 12-25 17:45–18:00 | $49,322.85 | $49,365.76 | +0.087% | UP |
| 12-25 17:30–17:45 | $49,427.77 | $49,322.85 | -0.212% | DOWN |

## ETH

- Windows on record: 1034 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.224%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 19:15–19:30 | $1,571.90 | $1,574.37 | +0.157% | UP |
| 12-25 19:00–19:15 | $1,575.34 | $1,571.90 | -0.218% | DOWN |
| 12-25 18:45–19:00 | $1,575.54 | $1,575.34 | -0.013% | DOWN |
| 12-25 18:30–18:45 | $1,575.29 | $1,575.54 | +0.016% | UP |
| 12-25 18:15–18:30 | $1,569.97 | $1,575.29 | +0.339% | UP |
| 12-25 18:00–18:15 | $1,569.72 | $1,569.97 | +0.016% | UP |
| 12-25 17:45–18:00 | $1,567.38 | $1,569.72 | +0.149% | UP |
| 12-25 17:30–17:45 | $1,569.82 | $1,567.38 | -0.155% | DOWN |

Updated 2026-12-25 19:34 UTC. Data: `data/kalshi/windows15.csv`.
