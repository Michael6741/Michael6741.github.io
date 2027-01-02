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

- Windows on record: 1766 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 12:15–12:30 | $47,150.77 | $47,025.37 | -0.266% | DOWN |
| 01-02 12:00–12:15 | $47,120.52 | $47,150.77 | +0.064% | UP |
| 01-02 11:45–12:00 | $47,116.05 | $47,120.52 | +0.009% | UP |
| 01-02 11:30–11:45 | $47,162.41 | $47,116.05 | -0.098% | DOWN |
| 01-02 11:15–11:30 | $47,096.57 | $47,162.41 | +0.140% | UP |
| 01-02 11:00–11:15 | $47,123.20 | $47,096.57 | -0.057% | DOWN |
| 01-02 10:45–11:00 | $47,107.18 | $47,123.20 | +0.034% | UP |
| 01-02 10:30–10:45 | $47,174.58 | $47,107.18 | -0.143% | DOWN |

## ETH

- Windows on record: 1766 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.218%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 12:15–12:30 | $1,533.50 | $1,531.48 | -0.132% | DOWN |
| 01-02 12:00–12:15 | $1,530.58 | $1,533.50 | +0.191% | UP |
| 01-02 11:45–12:00 | $1,528.95 | $1,530.58 | +0.107% | UP |
| 01-02 11:30–11:45 | $1,531.83 | $1,528.95 | -0.188% | DOWN |
| 01-02 11:15–11:30 | $1,525.99 | $1,531.83 | +0.383% | UP |
| 01-02 11:00–11:15 | $1,524.75 | $1,525.99 | +0.081% | UP |
| 01-02 10:45–11:00 | $1,525.41 | $1,524.75 | -0.043% | DOWN |
| 01-02 10:30–10:45 | $1,526.79 | $1,525.41 | -0.090% | DOWN |

Updated 2027-01-02 12:33 UTC. Data: `data/kalshi/windows15.csv`.
