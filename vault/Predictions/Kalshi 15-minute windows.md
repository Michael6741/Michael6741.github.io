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

- Windows on record: 537 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 258 up / 279 down (48% up)
- Typical move last 24h: ±0.145%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 13:00–13:15 | $46,473.78 | $47,106.08 | +1.361% | UP |
| 12-20 12:45–13:00 | $46,468.02 | $46,473.78 | +0.012% | UP |
| 12-20 12:30–12:45 | $46,535.53 | $46,468.02 | -0.145% | DOWN |
| 12-20 12:15–12:30 | $46,413.24 | $46,535.53 | +0.264% | UP |
| 12-20 12:00–12:15 | $46,471.73 | $46,413.24 | -0.126% | DOWN |
| 12-20 11:45–12:00 | $46,489.88 | $46,471.73 | -0.039% | DOWN |
| 12-20 11:30–11:45 | $46,466.00 | $46,489.88 | +0.051% | UP |
| 12-20 11:15–11:30 | $46,376.46 | $46,466.00 | +0.193% | UP |

## ETH

- Windows on record: 537 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 277 up / 260 down (52% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 13:00–13:15 | $1,554.85 | $1,568.53 | +0.880% | UP |
| 12-20 12:45–13:00 | $1,553.63 | $1,554.85 | +0.079% | UP |
| 12-20 12:30–12:45 | $1,554.32 | $1,553.63 | -0.044% | DOWN |
| 12-20 12:15–12:30 | $1,550.17 | $1,554.32 | +0.268% | UP |
| 12-20 12:00–12:15 | $1,550.93 | $1,550.17 | -0.049% | DOWN |
| 12-20 11:45–12:00 | $1,551.20 | $1,550.93 | -0.017% | DOWN |
| 12-20 11:30–11:45 | $1,548.89 | $1,551.20 | +0.149% | UP |
| 12-20 11:15–11:30 | $1,546.27 | $1,548.89 | +0.169% | UP |

Updated 2026-12-20 13:27 UTC. Data: `data/kalshi/windows15.csv`.
