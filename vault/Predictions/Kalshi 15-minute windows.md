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

- Windows on record: 1774 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 331 up / 341 down (49% up)
- Typical move last 24h: ±0.205%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 14:15–14:30 | $46,669.82 | $46,749.89 | +0.172% | UP |
| 01-02 14:00–14:15 | $46,841.65 | $46,669.82 | -0.367% | DOWN |
| 01-02 13:45–14:00 | $47,042.63 | $46,841.65 | -0.427% | DOWN |
| 01-02 13:30–13:45 | $47,060.63 | $47,042.63 | -0.038% | DOWN |
| 01-02 13:15–13:30 | $46,922.35 | $47,060.63 | +0.295% | UP |
| 01-02 13:00–13:15 | $46,954.99 | $46,922.35 | -0.070% | DOWN |
| 01-02 12:45–13:00 | $46,929.42 | $46,954.99 | +0.054% | UP |
| 01-02 12:30–12:45 | $47,025.37 | $46,929.42 | -0.204% | DOWN |

## ETH

- Windows on record: 1774 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.228%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 14:15–14:30 | $1,508.89 | $1,511.87 | +0.198% | UP |
| 01-02 14:00–14:15 | $1,522.42 | $1,508.89 | -0.889% | DOWN |
| 01-02 13:45–14:00 | $1,529.75 | $1,522.42 | -0.479% | DOWN |
| 01-02 13:30–13:45 | $1,529.68 | $1,529.75 | +0.005% | UP |
| 01-02 13:15–13:30 | $1,524.81 | $1,529.68 | +0.319% | UP |
| 01-02 13:00–13:15 | $1,524.88 | $1,524.81 | -0.005% | DOWN |
| 01-02 12:45–13:00 | $1,524.33 | $1,524.88 | +0.036% | UP |
| 01-02 12:30–12:45 | $1,531.48 | $1,524.33 | -0.467% | DOWN |

Updated 2027-01-02 14:36 UTC. Data: `data/kalshi/windows15.csv`.
