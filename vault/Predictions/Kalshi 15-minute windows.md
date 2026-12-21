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

- Windows on record: 582 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 279 up / 303 down (48% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 00:15–00:30 | $46,226.94 | $46,242.95 | +0.035% | UP |
| 12-21 00:00–00:15 | $46,404.31 | $46,226.94 | -0.382% | DOWN |
| 12-20 23:45–00:00 | $46,309.52 | $46,404.31 | +0.205% | UP |
| 12-20 23:30–23:45 | $46,320.42 | $46,309.52 | -0.024% | DOWN |
| 12-20 23:15–23:30 | $46,235.13 | $46,320.42 | +0.184% | UP |
| 12-20 23:00–23:15 | $45,921.00 | $46,235.13 | +0.684% | UP |
| 12-20 22:45–23:00 | $46,106.64 | $45,921.00 | -0.403% | DOWN |
| 12-20 22:30–22:45 | $46,239.26 | $46,106.64 | -0.287% | DOWN |

## ETH

- Windows on record: 582 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 302 up / 280 down (52% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 00:15–00:30 | $1,534.06 | $1,532.94 | -0.073% | DOWN |
| 12-21 00:00–00:15 | $1,540.10 | $1,534.06 | -0.392% | DOWN |
| 12-20 23:45–00:00 | $1,537.67 | $1,540.10 | +0.158% | UP |
| 12-20 23:30–23:45 | $1,536.62 | $1,537.67 | +0.068% | UP |
| 12-20 23:15–23:30 | $1,535.15 | $1,536.62 | +0.096% | UP |
| 12-20 23:00–23:15 | $1,523.52 | $1,535.15 | +0.763% | UP |
| 12-20 22:45–23:00 | $1,526.70 | $1,523.52 | -0.208% | DOWN |
| 12-20 22:30–22:45 | $1,531.56 | $1,526.70 | -0.317% | DOWN |

Updated 2026-12-21 00:34 UTC. Data: `data/kalshi/windows15.csv`.
