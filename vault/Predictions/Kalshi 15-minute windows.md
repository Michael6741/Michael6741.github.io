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

- Windows on record: 1742 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 333 up / 339 down (50% up)
- Typical move last 24h: ±0.189%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 06:15–06:30 | $46,965.00 | $46,936.59 | -0.060% | DOWN |
| 01-02 06:00–06:15 | $46,832.66 | $46,965.00 | +0.283% | UP |
| 01-02 05:45–06:00 | $46,844.47 | $46,832.66 | -0.025% | DOWN |
| 01-02 05:30–05:45 | $46,769.56 | $46,844.47 | +0.160% | UP |
| 01-02 05:15–05:30 | $46,973.67 | $46,769.56 | -0.434% | DOWN |
| 01-02 05:00–05:15 | $46,960.55 | $46,973.67 | +0.028% | UP |
| 01-02 04:45–05:00 | $46,980.30 | $46,960.55 | -0.042% | DOWN |
| 01-02 04:30–04:45 | $47,119.33 | $46,980.30 | -0.295% | DOWN |

## ETH

- Windows on record: 1742 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.211%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 06:15–06:30 | $1,529.17 | $1,527.74 | -0.093% | DOWN |
| 01-02 06:00–06:15 | $1,525.52 | $1,529.17 | +0.239% | UP |
| 01-02 05:45–06:00 | $1,524.05 | $1,525.52 | +0.097% | UP |
| 01-02 05:30–05:45 | $1,518.75 | $1,524.05 | +0.349% | UP |
| 01-02 05:15–05:30 | $1,531.37 | $1,518.75 | -0.824% | DOWN |
| 01-02 05:00–05:15 | $1,533.47 | $1,531.37 | -0.137% | DOWN |
| 01-02 04:45–05:00 | $1,535.08 | $1,533.47 | -0.105% | DOWN |
| 01-02 04:30–04:45 | $1,538.50 | $1,535.08 | -0.222% | DOWN |

Updated 2027-01-02 06:32 UTC. Data: `data/kalshi/windows15.csv`.
