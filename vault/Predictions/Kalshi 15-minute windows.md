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

- Windows on record: 1770 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 13:15–13:30 | $46,922.35 | $47,060.63 | +0.295% | UP |
| 01-02 13:00–13:15 | $46,954.99 | $46,922.35 | -0.070% | DOWN |
| 01-02 12:45–13:00 | $46,929.42 | $46,954.99 | +0.054% | UP |
| 01-02 12:30–12:45 | $47,025.37 | $46,929.42 | -0.204% | DOWN |
| 01-02 12:15–12:30 | $47,150.77 | $47,025.37 | -0.266% | DOWN |
| 01-02 12:00–12:15 | $47,120.52 | $47,150.77 | +0.064% | UP |
| 01-02 11:45–12:00 | $47,116.05 | $47,120.52 | +0.009% | UP |
| 01-02 11:30–11:45 | $47,162.41 | $47,116.05 | -0.098% | DOWN |

## ETH

- Windows on record: 1770 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.219%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 13:15–13:30 | $1,524.81 | $1,529.68 | +0.319% | UP |
| 01-02 13:00–13:15 | $1,524.88 | $1,524.81 | -0.005% | DOWN |
| 01-02 12:45–13:00 | $1,524.33 | $1,524.88 | +0.036% | UP |
| 01-02 12:30–12:45 | $1,531.48 | $1,524.33 | -0.467% | DOWN |
| 01-02 12:15–12:30 | $1,533.50 | $1,531.48 | -0.132% | DOWN |
| 01-02 12:00–12:15 | $1,530.58 | $1,533.50 | +0.191% | UP |
| 01-02 11:45–12:00 | $1,528.95 | $1,530.58 | +0.107% | UP |
| 01-02 11:30–11:45 | $1,531.83 | $1,528.95 | -0.188% | DOWN |

Updated 2027-01-02 13:33 UTC. Data: `data/kalshi/windows15.csv`.
