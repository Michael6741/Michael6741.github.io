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

- Windows on record: 1778 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 15:15–15:30 | $46,688.87 | $46,407.13 | -0.603% | DOWN |
| 01-02 15:00–15:15 | $46,656.26 | $46,688.87 | +0.070% | UP |
| 01-02 14:45–15:00 | $46,750.08 | $46,656.26 | -0.201% | DOWN |
| 01-02 14:30–14:45 | $46,749.89 | $46,750.08 | +0.000% | UP |
| 01-02 14:15–14:30 | $46,669.82 | $46,749.89 | +0.172% | UP |
| 01-02 14:00–14:15 | $46,841.65 | $46,669.82 | -0.367% | DOWN |
| 01-02 13:45–14:00 | $47,042.63 | $46,841.65 | -0.427% | DOWN |
| 01-02 13:30–13:45 | $47,060.63 | $47,042.63 | -0.038% | DOWN |

## ETH

- Windows on record: 1778 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.235%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 15:15–15:30 | $1,501.79 | $1,487.22 | -0.970% | DOWN |
| 01-02 15:00–15:15 | $1,505.28 | $1,501.79 | -0.232% | DOWN |
| 01-02 14:45–15:00 | $1,508.48 | $1,505.28 | -0.212% | DOWN |
| 01-02 14:30–14:45 | $1,511.87 | $1,508.48 | -0.224% | DOWN |
| 01-02 14:15–14:30 | $1,508.89 | $1,511.87 | +0.198% | UP |
| 01-02 14:00–14:15 | $1,522.42 | $1,508.89 | -0.889% | DOWN |
| 01-02 13:45–14:00 | $1,529.75 | $1,522.42 | -0.479% | DOWN |
| 01-02 13:30–13:45 | $1,529.68 | $1,529.75 | +0.005% | UP |

Updated 2027-01-02 15:33 UTC. Data: `data/kalshi/windows15.csv`.
