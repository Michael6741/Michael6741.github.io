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

- Windows on record: 398 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 188 up / 210 down (47% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 02:15–02:30 | $47,131.84 | $46,926.01 | -0.437% | DOWN |
| 12-19 02:00–02:15 | $46,992.22 | $47,131.84 | +0.297% | UP |
| 12-19 01:45–02:00 | $47,109.15 | $46,992.22 | -0.248% | DOWN |
| 12-19 01:30–01:45 | $46,648.10 | $47,109.15 | +0.988% | UP |
| 12-19 01:15–01:30 | $46,274.37 | $46,648.10 | +0.808% | UP |
| 12-19 01:00–01:15 | $46,234.31 | $46,274.37 | +0.087% | UP |
| 12-19 00:45–01:00 | $46,209.66 | $46,234.31 | +0.053% | UP |
| 12-19 00:30–00:45 | $45,742.06 | $46,209.66 | +1.022% | UP |

## ETH

- Windows on record: 398 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 202 up / 196 down (51% up)
- Typical move last 24h: ±0.289%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 02:15–02:30 | $1,565.20 | $1,564.80 | -0.026% | DOWN |
| 12-19 02:00–02:15 | $1,561.88 | $1,565.20 | +0.213% | UP |
| 12-19 01:45–02:00 | $1,566.19 | $1,561.88 | -0.275% | DOWN |
| 12-19 01:30–01:45 | $1,554.39 | $1,566.19 | +0.759% | UP |
| 12-19 01:15–01:30 | $1,545.48 | $1,554.39 | +0.577% | UP |
| 12-19 01:00–01:15 | $1,542.69 | $1,545.48 | +0.181% | UP |
| 12-19 00:45–01:00 | $1,543.69 | $1,542.69 | -0.065% | DOWN |
| 12-19 00:30–00:45 | $1,519.70 | $1,543.69 | +1.579% | UP |

Updated 2026-12-19 02:36 UTC. Data: `data/kalshi/windows15.csv`.
