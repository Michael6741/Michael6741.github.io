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

- Windows on record: 534 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 256 up / 278 down (48% up)
- Typical move last 24h: ±0.133%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 12:15–12:30 | $46,413.24 | $46,535.53 | +0.264% | UP |
| 12-20 12:00–12:15 | $46,471.73 | $46,413.24 | -0.126% | DOWN |
| 12-20 11:45–12:00 | $46,489.88 | $46,471.73 | -0.039% | DOWN |
| 12-20 11:30–11:45 | $46,466.00 | $46,489.88 | +0.051% | UP |
| 12-20 11:15–11:30 | $46,376.46 | $46,466.00 | +0.193% | UP |
| 12-20 11:00–11:15 | $46,353.42 | $46,376.46 | +0.050% | UP |
| 12-20 10:45–11:00 | $46,365.29 | $46,353.42 | -0.026% | DOWN |
| 12-20 10:30–10:45 | $46,330.11 | $46,365.29 | +0.076% | UP |

## ETH

- Windows on record: 534 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 275 up / 259 down (51% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 12:15–12:30 | $1,550.17 | $1,554.32 | +0.268% | UP |
| 12-20 12:00–12:15 | $1,550.93 | $1,550.17 | -0.049% | DOWN |
| 12-20 11:45–12:00 | $1,551.20 | $1,550.93 | -0.017% | DOWN |
| 12-20 11:30–11:45 | $1,548.89 | $1,551.20 | +0.149% | UP |
| 12-20 11:15–11:30 | $1,546.27 | $1,548.89 | +0.169% | UP |
| 12-20 11:00–11:15 | $1,546.85 | $1,546.27 | -0.037% | DOWN |
| 12-20 10:45–11:00 | $1,550.46 | $1,546.85 | -0.233% | DOWN |
| 12-20 10:30–10:45 | $1,549.30 | $1,550.46 | +0.075% | UP |

Updated 2026-12-20 12:34 UTC. Data: `data/kalshi/windows15.csv`.
