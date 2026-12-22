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

- Windows on record: 770 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 23:15–23:30 | $48,427.19 | $48,160.17 | -0.551% | DOWN |
| 12-22 23:00–23:15 | $48,723.28 | $48,427.19 | -0.608% | DOWN |
| 12-22 22:45–23:00 | $48,354.56 | $48,723.28 | +0.762% | UP |
| 12-22 22:30–22:45 | $48,710.58 | $48,354.56 | -0.731% | DOWN |
| 12-22 22:15–22:30 | $48,564.91 | $48,710.58 | +0.300% | UP |
| 12-22 22:00–22:15 | $47,946.57 | $48,564.91 | +1.290% | UP |
| 12-22 21:45–22:00 | $47,655.11 | $47,946.57 | +0.612% | UP |
| 12-22 21:30–21:45 | $47,726.47 | $47,655.11 | -0.149% | DOWN |

## ETH

- Windows on record: 770 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.311%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 23:15–23:30 | $1,558.42 | $1,548.99 | -0.605% | DOWN |
| 12-22 23:00–23:15 | $1,564.86 | $1,558.42 | -0.411% | DOWN |
| 12-22 22:45–23:00 | $1,551.98 | $1,564.86 | +0.830% | UP |
| 12-22 22:30–22:45 | $1,565.95 | $1,551.98 | -0.892% | DOWN |
| 12-22 22:15–22:30 | $1,564.47 | $1,565.95 | +0.095% | UP |
| 12-22 22:00–22:15 | $1,548.12 | $1,564.47 | +1.056% | UP |
| 12-22 21:45–22:00 | $1,539.71 | $1,548.12 | +0.546% | UP |
| 12-22 21:30–21:45 | $1,534.53 | $1,539.71 | +0.338% | UP |

Updated 2026-12-22 23:33 UTC. Data: `data/kalshi/windows15.csv`.
