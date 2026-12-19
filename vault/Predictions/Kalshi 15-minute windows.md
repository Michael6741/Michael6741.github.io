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

- Windows on record: 402 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 189 up / 213 down (47% up)
- Typical move last 24h: ±0.263%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 03:15–03:30 | $46,707.79 | $46,875.99 | +0.360% | UP |
| 12-19 03:00–03:15 | $46,720.62 | $46,707.79 | -0.028% | DOWN |
| 12-19 02:45–03:00 | $46,876.83 | $46,720.62 | -0.333% | DOWN |
| 12-19 02:30–02:45 | $46,926.01 | $46,876.83 | -0.105% | DOWN |
| 12-19 02:15–02:30 | $47,131.84 | $46,926.01 | -0.437% | DOWN |
| 12-19 02:00–02:15 | $46,992.22 | $47,131.84 | +0.297% | UP |
| 12-19 01:45–02:00 | $47,109.15 | $46,992.22 | -0.248% | DOWN |
| 12-19 01:30–01:45 | $46,648.10 | $47,109.15 | +0.988% | UP |

## ETH

- Windows on record: 402 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 205 up / 197 down (51% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 03:15–03:30 | $1,554.38 | $1,556.33 | +0.126% | UP |
| 12-19 03:00–03:15 | $1,553.74 | $1,554.38 | +0.041% | UP |
| 12-19 02:45–03:00 | $1,566.34 | $1,553.74 | -0.804% | DOWN |
| 12-19 02:30–02:45 | $1,564.80 | $1,566.34 | +0.098% | UP |
| 12-19 02:15–02:30 | $1,565.20 | $1,564.80 | -0.026% | DOWN |
| 12-19 02:00–02:15 | $1,561.88 | $1,565.20 | +0.213% | UP |
| 12-19 01:45–02:00 | $1,566.19 | $1,561.88 | -0.275% | DOWN |
| 12-19 01:30–01:45 | $1,554.39 | $1,566.19 | +0.759% | UP |

Updated 2026-12-19 03:33 UTC. Data: `data/kalshi/windows15.csv`.
