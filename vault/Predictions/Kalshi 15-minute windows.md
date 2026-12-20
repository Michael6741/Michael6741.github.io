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

- Windows on record: 546 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 261 up / 285 down (48% up)
- Typical move last 24h: ±0.165%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 15:15–15:30 | $46,186.02 | $46,314.12 | +0.277% | UP |
| 12-20 15:00–15:15 | $46,144.98 | $46,186.02 | +0.089% | UP |
| 12-20 14:45–15:00 | $46,247.87 | $46,144.98 | -0.223% | DOWN |
| 12-20 14:30–14:45 | $46,447.68 | $46,247.87 | -0.430% | DOWN |
| 12-20 14:15–14:30 | $46,490.02 | $46,447.68 | -0.091% | DOWN |
| 12-20 14:00–14:15 | $47,070.93 | $46,490.02 | -1.234% | DOWN |
| 12-20 13:45–14:00 | $47,131.15 | $47,070.93 | -0.128% | DOWN |
| 12-20 13:30–13:45 | $47,204.76 | $47,131.15 | -0.156% | DOWN |

## ETH

- Windows on record: 546 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 280 up / 266 down (51% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 15:15–15:30 | $1,525.09 | $1,529.29 | +0.275% | UP |
| 12-20 15:00–15:15 | $1,523.75 | $1,525.09 | +0.088% | UP |
| 12-20 14:45–15:00 | $1,528.76 | $1,523.75 | -0.328% | DOWN |
| 12-20 14:30–14:45 | $1,538.02 | $1,528.76 | -0.602% | DOWN |
| 12-20 14:15–14:30 | $1,538.74 | $1,538.02 | -0.047% | DOWN |
| 12-20 14:00–14:15 | $1,564.32 | $1,538.74 | -1.635% | DOWN |
| 12-20 13:45–14:00 | $1,565.23 | $1,564.32 | -0.058% | DOWN |
| 12-20 13:30–13:45 | $1,570.79 | $1,565.23 | -0.354% | DOWN |

Updated 2026-12-20 15:33 UTC. Data: `data/kalshi/windows15.csv`.
