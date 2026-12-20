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

- Windows on record: 573 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 275 up / 298 down (48% up)
- Typical move last 24h: ±0.162%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 22:00–22:15 | $46,368.26 | $46,395.85 | +0.059% | UP |
| 12-20 21:45–22:00 | $46,289.33 | $46,368.26 | +0.171% | UP |
| 12-20 21:30–21:45 | $46,617.54 | $46,289.33 | -0.704% | DOWN |
| 12-20 21:15–21:30 | $46,642.48 | $46,617.54 | -0.053% | DOWN |
| 12-20 21:00–21:15 | $46,570.94 | $46,642.48 | +0.154% | UP |
| 12-20 20:45–21:00 | $46,729.04 | $46,570.94 | -0.338% | DOWN |
| 12-20 20:30–20:45 | $46,796.27 | $46,729.04 | -0.144% | DOWN |
| 12-20 20:15–20:30 | $46,850.80 | $46,796.27 | -0.116% | DOWN |

## ETH

- Windows on record: 573 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 298 up / 275 down (52% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 22:00–22:15 | $1,536.30 | $1,538.20 | +0.124% | UP |
| 12-20 21:45–22:00 | $1,535.63 | $1,536.30 | +0.044% | UP |
| 12-20 21:30–21:45 | $1,548.36 | $1,535.63 | -0.822% | DOWN |
| 12-20 21:15–21:30 | $1,547.34 | $1,548.36 | +0.066% | UP |
| 12-20 21:00–21:15 | $1,544.39 | $1,547.34 | +0.191% | UP |
| 12-20 20:45–21:00 | $1,549.45 | $1,544.39 | -0.327% | DOWN |
| 12-20 20:30–20:45 | $1,551.87 | $1,549.45 | -0.156% | DOWN |
| 12-20 20:15–20:30 | $1,553.79 | $1,551.87 | -0.124% | DOWN |

Updated 2026-12-20 22:29 UTC. Data: `data/kalshi/windows15.csv`.
