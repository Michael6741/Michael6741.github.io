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

- Windows on record: 1738 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 05:15–05:30 | $46,973.67 | $46,769.56 | -0.434% | DOWN |
| 01-02 05:00–05:15 | $46,960.55 | $46,973.67 | +0.028% | UP |
| 01-02 04:45–05:00 | $46,980.30 | $46,960.55 | -0.042% | DOWN |
| 01-02 04:30–04:45 | $47,119.33 | $46,980.30 | -0.295% | DOWN |
| 01-02 04:15–04:30 | $47,089.74 | $47,119.33 | +0.063% | UP |
| 01-02 04:00–04:15 | $47,231.06 | $47,089.74 | -0.299% | DOWN |
| 01-02 03:45–04:00 | $47,276.11 | $47,231.06 | -0.095% | DOWN |
| 01-02 03:30–03:45 | $47,257.32 | $47,276.11 | +0.040% | UP |

## ETH

- Windows on record: 1738 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.209%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 05:15–05:30 | $1,531.37 | $1,518.75 | -0.824% | DOWN |
| 01-02 05:00–05:15 | $1,533.47 | $1,531.37 | -0.137% | DOWN |
| 01-02 04:45–05:00 | $1,535.08 | $1,533.47 | -0.105% | DOWN |
| 01-02 04:30–04:45 | $1,538.50 | $1,535.08 | -0.222% | DOWN |
| 01-02 04:15–04:30 | $1,536.67 | $1,538.50 | +0.119% | UP |
| 01-02 04:00–04:15 | $1,542.74 | $1,536.67 | -0.394% | DOWN |
| 01-02 03:45–04:00 | $1,544.27 | $1,542.74 | -0.099% | DOWN |
| 01-02 03:30–03:45 | $1,545.70 | $1,544.27 | -0.092% | DOWN |

Updated 2027-01-02 05:33 UTC. Data: `data/kalshi/windows15.csv`.
