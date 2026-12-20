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

- Windows on record: 542 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 259 up / 283 down (48% up)
- Typical move last 24h: ±0.160%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 14:15–14:30 | $46,490.02 | $46,447.68 | -0.091% | DOWN |
| 12-20 14:00–14:15 | $47,070.93 | $46,490.02 | -1.234% | DOWN |
| 12-20 13:45–14:00 | $47,131.15 | $47,070.93 | -0.128% | DOWN |
| 12-20 13:30–13:45 | $47,204.76 | $47,131.15 | -0.156% | DOWN |
| 12-20 13:15–13:30 | $47,106.08 | $47,204.76 | +0.209% | UP |
| 12-20 13:00–13:15 | $46,473.78 | $47,106.08 | +1.361% | UP |
| 12-20 12:45–13:00 | $46,468.02 | $46,473.78 | +0.012% | UP |
| 12-20 12:30–12:45 | $46,535.53 | $46,468.02 | -0.145% | DOWN |

## ETH

- Windows on record: 542 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 278 up / 264 down (51% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 14:15–14:30 | $1,538.74 | $1,538.02 | -0.047% | DOWN |
| 12-20 14:00–14:15 | $1,564.32 | $1,538.74 | -1.635% | DOWN |
| 12-20 13:45–14:00 | $1,565.23 | $1,564.32 | -0.058% | DOWN |
| 12-20 13:30–13:45 | $1,570.79 | $1,565.23 | -0.354% | DOWN |
| 12-20 13:15–13:30 | $1,568.53 | $1,570.79 | +0.144% | UP |
| 12-20 13:00–13:15 | $1,554.85 | $1,568.53 | +0.880% | UP |
| 12-20 12:45–13:00 | $1,553.63 | $1,554.85 | +0.079% | UP |
| 12-20 12:30–12:45 | $1,554.32 | $1,553.63 | -0.044% | DOWN |

Updated 2026-12-20 14:44 UTC. Data: `data/kalshi/windows15.csv`.
