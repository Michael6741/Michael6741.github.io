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

- Windows on record: 1762 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.201%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 11:15–11:30 | $47,096.57 | $47,162.41 | +0.140% | UP |
| 01-02 11:00–11:15 | $47,123.20 | $47,096.57 | -0.057% | DOWN |
| 01-02 10:45–11:00 | $47,107.18 | $47,123.20 | +0.034% | UP |
| 01-02 10:30–10:45 | $47,174.58 | $47,107.18 | -0.143% | DOWN |
| 01-02 10:15–10:30 | $46,971.74 | $47,174.58 | +0.432% | UP |
| 01-02 10:00–10:15 | $46,881.14 | $46,971.74 | +0.193% | UP |
| 01-02 09:45–10:00 | $46,975.32 | $46,881.14 | -0.201% | DOWN |
| 01-02 09:30–09:45 | $46,973.90 | $46,975.32 | +0.003% | UP |

## ETH

- Windows on record: 1762 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.217%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 11:15–11:30 | $1,525.99 | $1,531.83 | +0.383% | UP |
| 01-02 11:00–11:15 | $1,524.75 | $1,525.99 | +0.081% | UP |
| 01-02 10:45–11:00 | $1,525.41 | $1,524.75 | -0.043% | DOWN |
| 01-02 10:30–10:45 | $1,526.79 | $1,525.41 | -0.090% | DOWN |
| 01-02 10:15–10:30 | $1,522.64 | $1,526.79 | +0.273% | UP |
| 01-02 10:00–10:15 | $1,519.83 | $1,522.64 | +0.185% | UP |
| 01-02 09:45–10:00 | $1,523.94 | $1,519.83 | -0.270% | DOWN |
| 01-02 09:30–09:45 | $1,525.25 | $1,523.94 | -0.086% | DOWN |

Updated 2027-01-02 11:33 UTC. Data: `data/kalshi/windows15.csv`.
