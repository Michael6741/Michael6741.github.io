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

- Windows on record: 1746 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.190%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 07:15–07:30 | $46,916.44 | $46,930.42 | +0.030% | UP |
| 01-02 07:00–07:15 | $46,877.09 | $46,916.44 | +0.084% | UP |
| 01-02 06:45–07:00 | $46,842.97 | $46,877.09 | +0.073% | UP |
| 01-02 06:30–06:45 | $46,936.59 | $46,842.97 | -0.200% | DOWN |
| 01-02 06:15–06:30 | $46,965.00 | $46,936.59 | -0.060% | DOWN |
| 01-02 06:00–06:15 | $46,832.66 | $46,965.00 | +0.283% | UP |
| 01-02 05:45–06:00 | $46,844.47 | $46,832.66 | -0.025% | DOWN |
| 01-02 05:30–05:45 | $46,769.56 | $46,844.47 | +0.160% | UP |

## ETH

- Windows on record: 1746 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 07:15–07:30 | $1,525.41 | $1,526.87 | +0.096% | UP |
| 01-02 07:00–07:15 | $1,524.93 | $1,525.41 | +0.032% | UP |
| 01-02 06:45–07:00 | $1,522.97 | $1,524.93 | +0.129% | UP |
| 01-02 06:30–06:45 | $1,527.74 | $1,522.97 | -0.312% | DOWN |
| 01-02 06:15–06:30 | $1,529.17 | $1,527.74 | -0.093% | DOWN |
| 01-02 06:00–06:15 | $1,525.52 | $1,529.17 | +0.239% | UP |
| 01-02 05:45–06:00 | $1,524.05 | $1,525.52 | +0.097% | UP |
| 01-02 05:30–05:45 | $1,518.75 | $1,524.05 | +0.349% | UP |

Updated 2027-01-02 07:33 UTC. Data: `data/kalshi/windows15.csv`.
