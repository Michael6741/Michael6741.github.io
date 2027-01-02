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

- Windows on record: 1734 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 04:15–04:30 | $47,089.74 | $47,119.33 | +0.063% | UP |
| 01-02 04:00–04:15 | $47,231.06 | $47,089.74 | -0.299% | DOWN |
| 01-02 03:45–04:00 | $47,276.11 | $47,231.06 | -0.095% | DOWN |
| 01-02 03:30–03:45 | $47,257.32 | $47,276.11 | +0.040% | UP |
| 01-02 03:15–03:30 | $47,193.70 | $47,257.32 | +0.135% | UP |
| 01-02 03:00–03:15 | $47,186.79 | $47,193.70 | +0.015% | UP |
| 01-02 02:45–03:00 | $47,243.30 | $47,186.79 | -0.120% | DOWN |
| 01-02 02:30–02:45 | $47,175.60 | $47,243.30 | +0.143% | UP |

## ETH

- Windows on record: 1734 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 04:15–04:30 | $1,536.67 | $1,538.50 | +0.119% | UP |
| 01-02 04:00–04:15 | $1,542.74 | $1,536.67 | -0.394% | DOWN |
| 01-02 03:45–04:00 | $1,544.27 | $1,542.74 | -0.099% | DOWN |
| 01-02 03:30–03:45 | $1,545.70 | $1,544.27 | -0.092% | DOWN |
| 01-02 03:15–03:30 | $1,543.30 | $1,545.70 | +0.155% | UP |
| 01-02 03:00–03:15 | $1,543.18 | $1,543.30 | +0.008% | UP |
| 01-02 02:45–03:00 | $1,545.03 | $1,543.18 | -0.120% | DOWN |
| 01-02 02:30–02:45 | $1,543.99 | $1,545.03 | +0.067% | UP |

Updated 2027-01-02 04:34 UTC. Data: `data/kalshi/windows15.csv`.
