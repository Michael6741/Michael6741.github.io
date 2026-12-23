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

- Windows on record: 806 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.289%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 08:15–08:30 | $47,273.35 | $47,236.59 | -0.078% | DOWN |
| 12-23 08:00–08:15 | $47,390.12 | $47,273.35 | -0.246% | DOWN |
| 12-23 07:45–08:00 | $47,310.00 | $47,390.12 | +0.169% | UP |
| 12-23 07:30–07:45 | $47,345.88 | $47,310.00 | -0.076% | DOWN |
| 12-23 07:15–07:30 | $47,284.26 | $47,345.88 | +0.130% | UP |
| 12-23 07:00–07:15 | $47,227.07 | $47,284.26 | +0.121% | UP |
| 12-23 06:45–07:00 | $47,101.14 | $47,227.07 | +0.267% | UP |
| 12-23 06:30–06:45 | $47,199.77 | $47,101.14 | -0.209% | DOWN |

## ETH

- Windows on record: 806 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.295%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-23 08:15–08:30 | $1,523.34 | $1,520.89 | -0.161% | DOWN |
| 12-23 08:00–08:15 | $1,526.90 | $1,523.34 | -0.233% | DOWN |
| 12-23 07:45–08:00 | $1,524.99 | $1,526.90 | +0.125% | UP |
| 12-23 07:30–07:45 | $1,526.24 | $1,524.99 | -0.082% | DOWN |
| 12-23 07:15–07:30 | $1,521.55 | $1,526.24 | +0.308% | UP |
| 12-23 07:00–07:15 | $1,521.82 | $1,521.55 | -0.018% | DOWN |
| 12-23 06:45–07:00 | $1,519.48 | $1,521.82 | +0.154% | UP |
| 12-23 06:30–06:45 | $1,524.33 | $1,519.48 | -0.318% | DOWN |

Updated 2026-12-23 08:34 UTC. Data: `data/kalshi/windows15.csv`.
